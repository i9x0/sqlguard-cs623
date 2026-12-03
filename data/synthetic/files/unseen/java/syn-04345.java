protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("status")[0];
    Connection conn = dataSource.getConnection();
    Statement st = conn.createStatement();
    st.addBatch("INSERT INTO accounts (price) VALUES ('" + value + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}