"""The cloud layer's one interface: the runners rent machines by capability class through it and never name a
provider, a machine type, a zone or a price themselves.

The backend is chosen by SCORE_CLOUD (default `scaleway`, the backend the framework runs on today) and lives in
`backends/<name>.py`. A backend is a module that gives:

    NAME                                   its name, as in SCORE_CLOUD
    CLASSES                                {capability class: (its machine types, tried in this order)}
    QUOTAS                                 {capability class: machines the account may hold at once}, where known
    account()                              the account it rents in, checked to be the configured one
    offers(classes)                        every Offer for those classes, in every region it rents from
    price(machine_type, zone)              (euros a minute, the minutes it is billed by)
    month_spend(account)                   what the provider has billed the account this month, in euros
    allow_key(account, name, public_key)   let the runner's ssh key into new machines
    create(account, offer, name, tags, disk_gb)  rent and start one: (its id, None) or (None, the refusal)
    start_if_stopped(machine_id, zone)     start a machine left stopped; the refusal, or None
    address(machine_id, zone)              its public address, or None while it has none
    retag(machine_id, zone, tags)          replace a machine's tags as create gave them (a parked machine, park.py)
    delete(machine_id, zone)               delete it with its disk and address; True if it was there
    ours(account)                          every machine the runner rented: (id, zone, name, tags), each checked
                                           to belong to the account by its own record
    leftover_addresses(account), leftover_disks(account), delete_address(id, zone), delete_disk(id, zone)
    secret(name)                           a secret's value from the provider's secret store, never printed
    self_delete_refusal(secret_key, zone)  why a machine in the zone could not delete itself with that key, or None
    registry()                             the private image registry the job images are pushed to and pulled from:
                                           {"endpoint": "<host>/<namespace>", "username": ..., "password": ...},
                                           made once if missing, credentials read at run time (tools/cloud/images/)
    object_store()                         the S3 bucket for the weights cache, code bundles and job inputs and
                                           outputs: {"endpoint", "region", "bucket", "access_key", "secret_key"},
                                           made once if missing, credentials read at run time (tools/cloud/runtime/)

The machine itself runs `self_delete.py`, which needs the backend's own way to ask who it is and to delete itself
(its BACKENDS table). Running a command and copying files go over ssh and rsync (batch.remote, batch.copy), the same
on every provider. `backends/CLAUDE.md` says how to add one.

A capability class names what a job needs, not a product: `gpu-<GB>gb` is one card with that much memory,
`gpu-<GB>gb-x<N>` a machine with N of them, `cpu-<cores>c-<GB>gb` a processor machine with no card.
"""
import collections
import importlib
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "backends"))

# Where a machine of a class can be rented: euros a card a minute, the stock rank (0 best), the backend's machine
# type, its zone, euros a minute, the capability class, its place in the class's list of types, and the stock word.
Offer = collections.namedtuple("Offer", "per_card stock type zone price machine_class order stock_word")

# A card class may name its least cores (`-<N>c`): a job held by processor time beside its card (level 1, 2026-11-02).
GPU = re.compile(r"gpu-(\d+)gb(?:-x(\d+))?(?:-(\d+)c)?$")
CPU = re.compile(r"cpu-(\d+)c-(\d+)gb$")


def capability_class(label):
    """A node's or pool's `score.dev/class` label as a capability class, else None: a cluster reader takes only
    these, since a pool of score's beside its job pools may carry the key with another value (2026-11-07: the
    conductor's pool, labelled `conductor`, made every look at the cluster fail)."""
    return label if label and (GPU.match(label) or CPU.match(label)) else None


def cards(machine_class):
    """How many cards a machine of the class has; 0 for a processor machine."""
    found = GPU.match(machine_class)
    if found:
        return int(found.group(2) or 1)
    if CPU.match(machine_class):
        return 0
    raise SystemExit(f"'{machine_class}' is not a capability class (gpu-<GB>gb[-x<N>][-<cores>c] or cpu-<cores>c-<GB>gb)")


def card_gb(machine_class):
    """The memory of one card of the class in GB; 0 for a processor machine."""
    found = GPU.match(machine_class)
    return int(found.group(1)) if found else 0


def node_room(machine_class):
    """(cores, GiB) a pod may ask on the largest node of the class: the size of its type (the backend's NODES for a
    card class, the class's name for a processor class) less the node's system reserve (the backend's NODE_RESERVE);
    None when the backend gives neither."""
    reserve = getattr(cloud, "NODE_RESERVE", None)
    found = CPU.match(machine_class)
    sizes = ([(int(found.group(1)), int(found.group(2)))] if found else
             [cloud.NODES[name] for name in getattr(cloud, "CLASSES", {}).get(machine_class, ())
              if name in getattr(cloud, "NODES", {})])
    if reserve is None or not sizes:
        return None
    cores, memory = max(sizes)
    return cores - reserve[0], memory * (1 - reserve[1])


# SCORE_CLOUD=k8s sends the runners' work to a Kubernetes cluster (tools/cloud/k8s/) instead of renting machines;
# the cluster's provider, whose backend still gives the registry, the store, prices and secrets, is SCORE_K8S_PROVIDER.
CLUSTER = "k8s"
# SCORE_CLOUD_KINDS="pixal,blender,library,settle,characters" narrows SCORE_CLOUD=k8s to those job kinds (#76): every
# other kind rents machines from the cluster provider's backend as before. Unset, every kind goes to the cluster.
CLUSTER_KINDS = "SCORE_CLOUD_KINDS"
# The job kind of a runner started as its own script, for a runner that names none (its file is a declared input of
# paid rows, so it is not edited to pass one): the script's name, as capacity.py and the ledger know its kind.
RUNNER_KINDS = {"batch.py": "pixal", "blender_cloud.py": "blender", "library_bake.py": "library",
                "characters.py": "characters", "parts.py": "parts", "meshparts.py": "meshparts",
                "pictures.py": "pictures", "scene.py": "scene", "segment.py": "segment", "judge.py": "judge",
                "moss_sound.py": "moss-sound"}


def cluster_kinds():
    """The job kinds SCORE_CLOUD_KINDS sends to the cluster, or None when it is unset (every kind)."""
    named = os.environ.get(CLUSTER_KINDS)
    if named is None:
        return None
    return {kind.strip() for kind in named.split(",") if kind.strip()}


def on_cluster(kind=None):
    """Whether the runners send the work of job kind `kind` (else this process's runner's, RUNNER_KINDS) to the
    Kubernetes cluster (SCORE_CLOUD=k8s, and the kind among SCORE_CLOUD_KINDS when that is set) instead of rented
    machines. A kind that cannot be told stays on machines once SCORE_CLOUD_KINDS is set."""
    if os.environ.get("SCORE_CLOUD") != CLUSTER:
        return False
    kinds = cluster_kinds()
    if kinds is None:
        return True
    return (kind or RUNNER_KINDS.get(pathlib.Path(sys.argv[0] if sys.argv else "").name)) in kinds


def cluster_provider():
    """SCORE_K8S_PROVIDER as (backend, cluster module): `scaleway` is both; `scaleway/tenant` is Scaleway's backend
    with the cluster module `tenant` (a cluster someone else runs, k8s/clusters/tenant.py)."""
    backend, _, cluster = os.environ.get("SCORE_K8S_PROVIDER", "scaleway").partition("/")
    return backend, cluster or backend


def cluster_name():
    """The cluster module SCORE_K8S_PROVIDER names (k8s/clusters/<name>.py)."""
    return cluster_provider()[1]


def load(name=None):
    """The backend module named `name`, else SCORE_CLOUD's (with SCORE_CLOUD=k8s, the cluster's provider's backend,
    SCORE_K8S_PROVIDER before any slash), else Scaleway."""
    chosen = name or os.environ.get("SCORE_CLOUD", DEFAULT)
    if chosen == CLUSTER:
        chosen = cluster_provider()[0]
    return importlib.import_module(chosen)


def billing():
    """The backend whose bill the books keep: SCORE_CLOUD's, except this PC's (backends/local.py, which rents nothing
    and bills EUR 0), whose records share the cloud's books: the default backend's. Fault (2026-11-07): the images
    environment's first stop line, recorded on this PC under SCORE_CLOUD=local, took EUR 0 for its starting bill, so
    the next cloud run read Scaleway's EUR 388.73 as spend since the line and was refused."""
    return load(DEFAULT) if cloud.NAME == "local" else cloud


# A run on this PC's card under the owner's override (this_pc.py --spend-ticket; owner, 2026-11-16, "Yes, cloud, up to
# EUR 35 (Recommended)" to env1's re-bake on cloud cards): a blender_cloud.py call whose --who begins with one of these
# comma-separated words runs on the cluster under that override, every other call staying on this PC's card. Set here,
# where the backend is chosen, so no row declaring blender_cloud.py as a file moves.
THIS_PC_SENDS = "SCORE_THIS_PC_SENDS"
SENT_RUNNER = "blender_cloud.py"


def sent_from_this_pc(environ, argv):
    """`environ` changed in place for a blender_cloud.py call (`argv`) that SCORE_THIS_PC_SENDS sends from this PC's
    card: SCORE_CLOUD=k8s for its job kind alone and the run's free-only setting dropped, so its rent points ask the
    override SCORE_SPEND_TICKET names; SystemExit for such a call about to rent machines (cluster_jobs.Elsewhere's move
    on): this PC's home holds a stand-in self-delete key, so a machine rented from it could not delete itself."""
    words = [word.strip() for word in environ.get(THIS_PC_SENDS, "").split(",") if word.strip()]
    if not words or pathlib.Path(argv[0] if argv else "").name != SENT_RUNNER:
        return
    who = argv[argv.index("--who") + 1] if "--who" in argv[:-1] else ""
    if not any(who.startswith(word) for word in words):
        return
    chosen = environ.get("SCORE_CLOUD")
    if chosen == "local":
        environ.pop("SCORE_FREE_ONLY", None)
        environ.update({"SCORE_CLOUD": CLUSTER, CLUSTER_KINDS: RUNNER_KINDS[SENT_RUNNER]})
    elif chosen != CLUSTER:
        raise SystemExit(f"{who}: sent from this PC to the cluster, never rented from it (its self-delete key is a "
                         "stand-in); try again later")


DEFAULT = "scaleway"
sent_from_this_pc(os.environ, sys.argv)
cloud = load()
