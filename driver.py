# driver programme is essentially populate.sql
# demos the def functions from other modules by calling them with real values
# should import all modules

from Trainer import Trainer
from Ps import Ps
from Res import Res
from Cs import Cs


def section(title: str) -> None:
    """Print a section header, to keep the demo output readable."""
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")


def main() -> None:
    ranch = Cs()

    # ---- Adding species ----
    section("Adding Pokemon species")
    ranch.add_aPs(Ps(1, "Eevee", "Normal", 45.0, 2))
    ranch.add_aPs(Ps(2, "Bulbasaur", "Grass", 30.0, 20))
    ranch.add_aPs(Ps(3, "Charmander", "Fire", 0.0, 5))  # free promo batch
    for aPs in ranch.ps.values():
        print(aPs)

    print("\nTrying to add a species with a duplicate id (should fail):")
    try:
        ranch.add_aPs(Ps(1, "Eevee (2nd batch)", "Normal", 40.0, 3))
    except ValueError as e:
        print(f"  Rejected: {e}")

    print("\nTrying to add a species with a negative price (should fail):")
    try:
        Ps(4, "Broken", "Fire", -5.0, 10)
    except ValueError as e:
        print(f"  Rejected: {e}")

    # ---- Adding trainers ----
    section("Adding trainers")
    ranch.add_aTrainer(Trainer(101, "Ash", email="ash@example.com"))
    ranch.add_aTrainer(Trainer(102, "Misty", phone="021-555-1234"))
    for aTrainer in ranch.trainers.values():
        print(aTrainer)

    print("\nTrying to add a trainer with a duplicate id (should fail):")
    try:
        ranch.add_aTrainer(Trainer(101, "Ash Duplicate", email="ash2@example.com"))
    except ValueError as e:
        print(f"  Rejected: {e}")

    print("\nTrying to add a trainer with no email or phone (should fail):")
    try:
        Trainer(103, "No Contact Info")
    except ValueError as e:
        print(f"  Rejected: {e}")

    # ---- Checking stock before reserving ----
    section("Checking stock before reserving (phone enquiry scenario)")
    print(f"Enough Eevee for 5? {ranch.ps[1].enough(5)}")
    print(f"Enough Eevee for 2? {ranch.ps[1].enough(2)}")

    # ---- Placing a normal reservation ----
    section("Placing a normal reservation")
    res1 = ranch.make_reservation(101, "Ash", "Bulbasaur", 3, "14-08-2026")
    print(res1)
    print(f"Bulbasaur qty immediately after reservation: {ranch.ps[2].qty}")

    # ---- The exact overselling scenario Kai described ----
    section("Preventing overselling (Kai's Eevee problem)")
    print("Only 2 Eevee left. Trying to reserve 5 (should fail):")
    try:
        ranch.make_reservation(102, "Misty", "Eevee", 5, "14-08-2026")
    except ValueError as e:
        print(f"  Rejected: {e}")
    print(f"Eevee qty is unaffected by the rejected reservation: {ranch.ps[1].qty}")

    # ---- Invalid quantity ----
    section("Rejecting a reservation for zero Pokemon (Kai's other mistake)")
    try:
        ranch.make_reservation(102, "Misty", "Eevee", 0, "14-08-2026")
    except ValueError as e:
        print(f"  Rejected: {e}")

    # ---- A free Pokemon (price = 0) ----
    section("A free promo Pokemon (price = 0 is allowed)")
    res_free = ranch.make_reservation(102, "Misty", "Charmander", 2, "14-08-2026")
    print(res_free)

    # ---- Bulk discount ----
    section("Bulk discount (10 or more of the same species)")
    res2 = ranch.make_reservation(102, "Misty", "Bulbasaur", 10, "14-08-2026")
    print(res2)
    print("  (10 x $30.00 = $300.00, minus 10% = $270.00 -> tcost shown above)")

    # ---- Cancelling a pending reservation ----
    section("Cancelling a pending reservation restores stock")
    print(f"Bulbasaur qty before cancel: {ranch.ps[2].qty}")
    res2.resolve("cancelled")
    print(f"Reservation {res2.id} status: {res2.status}")
    print(f"Bulbasaur qty after cancel:  {ranch.ps[2].qty}")

    # ---- Reactivating a cancelled reservation ----
    section("Reactivating a cancelled reservation re-commits stock")
    res2.resolve("pending")
    print(f"Reservation {res2.id} status: {res2.status}")
    print(f"Bulbasaur qty after reactivating: {ranch.ps[2].qty}")

    # ---- Cannot cancel a collected reservation ----
    section("Cannot cancel a reservation once collected")
    res1.resolve("collected")
    print(f"Reservation {res1.id} status: {res1.status}")
    try:
        res1.resolve("cancelled")
    except ValueError as e:
        print(f"  Rejected: {e}")

    # ---- Ambiguous trainer name safety check ----
    section("Trainer ID/name mismatch is caught")
    try:
        ranch.make_reservation(101, "Misty", "Bulbasaur", 1, "14-08-2026")
    except ValueError as e:
        print(f"  Rejected: {e}")

    # ---- Trainer reservation history ----
    section("Trainer reservation history")
    history = ranch.SELECT_FROM_res(ranch.trainers[102])
    print(f"Reservation history for {ranch.trainers[102].name}:")
    for r in history.values():
        print(f"  {r}")

    # ---- Filtering species by type ----
    section("Filtering species by type")
    grass_types = ranch.SELECT_FROM_ps("Grass")
    print("Grass-type species:")
    for p in grass_types.values():
        print(f"  {p}")

    # ---- Full reporting ----
    section("Full ranch report")
    print(f"Species: {len(ranch.ps)}, Trainers: {len(ranch.trainers)}, Reservations: {len(ranch.res)}")
    print("\nAll reservations on record:")
    for r in ranch.res.values():
        print(f"  {r}")


if __name__ == "__main__":
    main()