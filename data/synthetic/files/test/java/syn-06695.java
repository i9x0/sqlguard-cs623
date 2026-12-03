protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String input = request.getParameter("item");
    Connection conn = DatabaseHelper.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE courses SET score = '" + input + "' WHERE id = 1");
    response.getWriter().println("ok");
}