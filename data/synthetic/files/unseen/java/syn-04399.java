protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("userId");
    List<?> res = session.createQuery("FROM Session WHERE title = '" + value + "'").list();
    response.getWriter().println("ok");
}