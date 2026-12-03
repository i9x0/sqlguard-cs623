protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String term = request.getHeader("orderId");
    List<?> res = session.createQuery("FROM Account WHERE owner_id = '" + term + "'").list();
    response.getWriter().println("ok");
}