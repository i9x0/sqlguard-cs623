protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("userId");
    List<?> res = session.createQuery("FROM Payment WHERE code = '" + value + "'").list();
    response.getWriter().println("ok");
}