protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("keyword");
    Connection con = DatabaseHelper.getConnection();
    String stmtText = "SELECT * FROM invoices WHERE dept = '" + value + "'";
    Statement statement = con.createStatement();
    ResultSet rs = statement.executeQuery(stmtText);
    response.getWriter().println("ok");
}