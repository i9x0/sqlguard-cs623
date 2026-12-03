protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("city")[0];
    Connection con = DatabaseHelper.getConnection();
    if (!Arrays.asList("role", "phone", "id").contains(input)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = con.createStatement().executeQuery("SELECT * FROM students ORDER BY " + input);
    response.getWriter().println("ok");
}