protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("code")[0];
    Connection con = DatabaseHelper.getConnection();
    String sql = "SELECT score, role FROM logs ORDER BY " + userInput;
    ResultSet rs = con.createStatement().executeQuery(sql);
    response.getWriter().println("ok");
}