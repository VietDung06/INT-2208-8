import org.junit.Test;

import static org.junit.Assert.assertEquals;

public class TriangleTest {
    Triangle triangle = new Triangle();
    @Test
    public void testInvalidInputSideAZero() {
        assertEquals("Invalid Input", triangle.whatTriangle(0,50,50));
    }

    @Test
    public void testInvalidInputSideAGreaterThan100() {
        assertEquals("Invalid Input", triangle.whatTriangle(11,20,50));
    }

    @Test
    public void testInvalidInputSideBZero() {
        assertEquals("Invalid Input", triangle.whatTriangle(50,0,50));
    }

    @Test
    public void testInvalidInputSideCGreaterThan100() {
        assertEquals("Invalid Input", triangle.whatTriangle(50,50,101));
    }

    @Test
    public void testNotATriangleViolatesInequality1() {
        assertEquals("Not a Triangle", triangle.whatTriangle(10,20,50));
    }

    @Test
    public void testNotATriangleViolatesInequality2() {
        assertEquals("Not a Triangle", triangle.whatTriangle(1,2,3));
    }

    @Test
    public void testEquilateralTriangle1() {
        assertEquals("Equilateral", triangle.whatTriangle(50,50,50));
    }

    @Test
    public void testEquilateralTriangle2() {
        assertEquals("Equilateral", triangle.whatTriangle(100,100,100));
    }

    @Test
    public void testIsoscelesTriangle1() {
        assertEquals("Isosceles", triangle.whatTriangle(50,50,40));
    }

    @Test
    public void testIsoscelesTriangle2() {
        assertEquals("Isosceles", triangle.whatTriangle(40,50,50));
    }

    @Test
    public void testIsoscelesTriangle3() {
        assertEquals("Isosceles", triangle.whatTriangle(50,40,50));
    }

    @Test
    public void testScaleneTriangle1() {
        assertEquals("Scalene", triangle.whatTriangle(3,4,5));
    }

    @Test
    public void testScaleneTriangle2() {
        assertEquals("Scalene", triangle.whatTriangle(98,99,100));
    }
}