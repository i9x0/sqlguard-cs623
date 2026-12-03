protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String status = request.getHeader("status");
    List<?> res = session.createQuery("FROM Employee WHERE created_at = '" + status + "'").list();
    response.getWriter().println("ok");
}