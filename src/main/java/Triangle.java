public class Triangle {
    private static final int MIN_SIDE = 1;
    private static final int MAX_SIDE = 100;
    public String whatTriangle(Object a, Object b, Object c) {
        if (!(a instanceof Integer) || !(b instanceof Integer) || !(c instanceof Integer)) {
            return "Invalid Input";
        }
        int x = (Integer) a;
        int y = (Integer) b;
        int z = (Integer) c;

        if (x < MIN_SIDE || x > MAX_SIDE ||
            y < MIN_SIDE || y > MAX_SIDE ||
            z < MIN_SIDE || z > MAX_SIDE) {
            return "Invalid Input";
        }

        if(x + y <= z ||
           x + z <= y ||
           y + z <= x
        ) {
            return "Not a Triangle";
        }

        if (x == y && x == z) {
            return "Equilateral";
        }

        if (x == y || x == z || y == z) {
            return "Isosceles";
        }

        return "Scalene";

    }
}
