protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("keyword");
    Connection con = DatabaseHelper.getConnection();
    if (!Arrays.asList("id", "username", "id").contains(userInput)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = con.createStatement().executeQuery("SELECT id, username FROM payments ORDER BY " + userInput);
    response.getWriter().println("ok");
}