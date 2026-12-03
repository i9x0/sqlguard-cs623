protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String value = request.getParameterValues("code")[0];
    Connection conn = dataSource.getConnection();
    Statement st = conn.createStatement();
    ResultSet rs = st.executeQuery("SELECT * FROM posts WHERE score = '" + value + "'");
    response.getWriter().println("ok");
}