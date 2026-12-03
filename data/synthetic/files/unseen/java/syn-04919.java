protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String userInput = request.getHeader("status");
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO users (status) VALUES ('" + userInput + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}