protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("item")[0];
    Connection conn = dataSource.getConnection();
    String sql = "SELECT score, city FROM tickets WHERE score = '" + userInput + "'";
    Statement st = conn.createStatement();
    ResultSet rs = st.executeQuery(sql);
    response.getWriter().println("ok");
}