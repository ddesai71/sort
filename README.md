Overview
This project implements a robotic arm sorting algorithm for Smarter Technology's fulfillment center. It categorizes packages into STANDARD, SPECIAL, or REJECTED stacks based on their dimensions and mass.

Design Decisions & Code Quality

    Time Complexity: O(1). The logic relies on simple arithmetic and conditional checks, which execute in constant time regardless of input size.

    Space Complexity: O(1). No additional memory structures are created.

    Readability: I prioritized clean, self-documenting code. The constraints for is_bulky and is_heavy are evaluated first and stored as booleans, making the final routing logic incredibly easy to read.

    Edge Cases: Added input validation to catch non-physical packages (zero or negative mass/dimensions).

Testing
The submission includes a standard Python unittest suite covering:

    Standard packages.

    Bulky-only packages (testing both the volume trigger and the single-dimension trigger).

    Heavy-only packages.

    Rejected packages (triggering multiple conditions simultaneously).

    Boundary edge cases (e.g., packages sitting at exactly 149cm or 19.9kg).