protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("term")[0];
    Connection connection = DatabaseHelper.getConnection();
    int id = Integer.parseInt(term);
    ResultSet rs = connection.createStatement().executeQuery("SELECT username, score FROM employees WHERE id = " + id);
    response.getWriter().println("ok");
}