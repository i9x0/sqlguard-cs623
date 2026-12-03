protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String orderId = request.getParameter("orderId");
    List<?> res = session.createQuery("FROM User WHERE code = '" + orderId + "'").list();
    response.getWriter().println("ok");
}