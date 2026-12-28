/* 애드지니 AD GENIE — 공통 스크립트 */
(function () {
  'use strict';

  /* ---------- 모바일 메뉴 ---------- */
  var nav = document.getElementById('mainNav');
  var toggle = document.getElementById('navToggle');
  if (nav && toggle) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', '메뉴 열기');
      }
    });
    document.addEventListener('click', function (e) {
      if (!nav.classList.contains('open')) return;
      if (nav.contains(e.target) || toggle.contains(e.target)) return;
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', '메뉴 열기');
    });
  }

  /* ---------- 스크롤 등장 효과 ---------- */
  var reveals = Array.prototype.slice.call(document.querySelectorAll('.reveal'));
  if (reveals.length) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('in');
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
      reveals.forEach(function (el) { io.observe(el); });
    } else {
      reveals.forEach(function (el) { el.classList.add('in'); });
    }
  }

  /* ---------- 요금제 CTA → 상담 폼 관심 서비스 자동 선택 ---------- */
  var planLinks = Array.prototype.slice.call(document.querySelectorAll('[data-plan]'));
  var serviceSelect = document.getElementById('f-service');
  var messageField = document.getElementById('f-message');
  planLinks.forEach(function (link) {
    link.addEventListener('click', function () {
      if (serviceSelect) serviceSelect.value = '문의 전환 올인원 패키지';
      if (messageField && !messageField.value.trim()) {
        messageField.value = '관심 패키지: ' + link.getAttribute('data-plan') + '\n';
      }
    });
  });

  /* ---------- 상담 신청 폼 → 메일 앱으로 전송 ---------- */
  var form = document.getElementById('consultForm');
  var statusEl = document.getElementById('formStatus');
  if (form && statusEl) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var company = (form.elements['company'].value || '').trim();
      var phone = (form.elements['phone'].value || '').trim();
      var service = form.elements['service'].value || '미선택';
      var message = (form.elements['message'].value || '').trim();

      if (!company) {
        statusEl.classList.add('err');
        statusEl.textContent = '업체명을 입력해 주세요.';
        form.elements['company'].focus();
        return;
      }
      if (!phone) {
        statusEl.classList.add('err');
        statusEl.textContent = '연락처를 입력해 주세요.';
        form.elements['phone'].focus();
        return;
      }

      statusEl.classList.remove('err');
      var subject = '[애드지니 상담 신청] ' + company;
      var body = [
        '업체명: ' + company,
        '연락처: ' + phone,
        '관심 서비스: ' + service,
        '',
        '문의 내용:',
        message || '(없음)',
        '',
        '— 애드지니 홈페이지 상담 신청 폼에서 발송'
      ].join('\n');

      statusEl.textContent = '메일 앱을 여는 중입니다… 메일이 열리지 않으면 rira3659@naver.com 또는 010-2201-9563으로 연락 주세요.';
      window.location.href = 'mailto:rira3659@naver.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  }
})();
