protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("uid");
    List<?> res = session.createQuery("FROM Product WHERE city = '" + value + "'").list();
    response.getWriter().println("ok");
}