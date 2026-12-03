protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("userId");
    List<?> res = session.createQuery("FROM Device WHERE status = '" + userInput + "'").list();
    response.getWriter().println("ok");
}