public class Test {
    public static void main(String[] args) {
        String s = "hello";
        if (s != null) {          // useless null check: s can never be null here
            System.out.println(s);
        }
        int unused = 42;          // unused variable
    }
}
