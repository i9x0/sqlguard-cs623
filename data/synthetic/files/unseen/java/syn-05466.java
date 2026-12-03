protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("orderId");
    Connection con = dataSource.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO payments (name) VALUES ('" + userInput + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}