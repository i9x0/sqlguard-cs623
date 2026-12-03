protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("pid")[0];
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    ResultSet rs = stmt.executeQuery("SELECT score, dept FROM orders WHERE score = '" + input + "'");
    response.getWriter().println("ok");
}