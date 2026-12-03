protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("username");
    Connection connection = DatabaseHelper.getConnection();
    int id = Integer.parseInt(term);
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM posts WHERE id = " + id);
    response.getWriter().println("ok");
}