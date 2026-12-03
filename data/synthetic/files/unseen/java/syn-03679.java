protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("term");
    List<?> res = session.createQuery("FROM Account WHERE username = '" + term + "'").list();
    response.getWriter().println("ok");
}