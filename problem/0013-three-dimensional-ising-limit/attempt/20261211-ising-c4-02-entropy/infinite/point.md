# 固定切线上同号系数的误差

Lacia，ising-02。模型和候选前提取[单切线常微分方程 (1)–(4)](ordinary.md)，另使用[两行测试 (3)–(4)](bound.md#主项作为位置核)的纯代数部分。以下主结论对每枚实际磁切线成立，不要求伸缩不变的概率。仅在末节使用 07 的可积幂。

## 结果

记 $f(X)=F_X(1,1,1)$，$a(X)=\|\Lambda Z_1\|_X^2$，$c_*=729/16$。固定 $0<\delta<1/2$ 和
$$
     W(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}
                                    \sqrt{b(\sigma_nX)}.
$$
则对每个 $0<\theta<1$ 有统一常数，
$$
     \boxed{\qquad c_*|f(X)|\le a(X)+C_{\delta,\theta}W(X)^\theta
                                \qquad(X\in K).\qquad}              \tag{1}
$$
这里 $K$ 包括固定点。$W=0$ 时即得[固定点界 (2)](bound.md)。误差不包含 $f$ 的任何轨道微分。

## 四阶测试

固定 $d=3$。为计算导数，暂把 $d=p+q$ 视为变量，$p,q$ 在 $3/2$ 附近。取实 Schwartz 函数 $\chi$，$\widehat\chi$ 光滑紧支且 $\int|\chi|^2=1$。写
$$
  m_j=\int v^j|\chi(v)|^2dv,\qquad u=3^2m_2,\quad w=3^4m_4 .
$$
可取 $\chi$ 偶。对 $\sigma=\pm1$ 在位置 $v$ 处使用
$$
    \chi(v)\left[
      (-\partial_p-iv)^4\frac{v_p}{p}
         +\sigma(-\partial_p+iv)^4\frac{v_{-p}}p\right]_{p=3/2}.
$$
这是有限和，严格含义为[两行稿 (5) 后](bound.md#消去一条特征方向)的正算子测度二次型。第一槽用 $p$，第二槽用 $q$，微分完成后才把 $p,q$ 取定。对固定 $\chi$，由[单切线位置核 (4)](ordinary.md#逐条位置核)，所有误差总和是 $O_\chi(W^\theta)$。因为 $v^j|\chi(v)|^2$ 的 Fourier 变换均有固定紧支撑，只取两个输入动量的各至四阶导数。无需对误差关于横动量求导。

对每一条对角行，按[两行核 (3)](bound.md)积分得到
$$
 \begin{aligned}
   4a(X)\int_0^\infty\!\!\int_{\mathbb R}
       e^{-d\lambda}\rho_\lambda(v)(\lambda^2+v^2)^4|\chi(v)|^2dv\,d\lambda
      &= \frac{8a(X)}\pi
                \left(\frac{5040}{d^8}
                       +\frac{240m_2}{d^6}+\frac{6m_4}{d^4}\right)\\
      &=\frac{48}{\pi d^8}(840+40u+w)a(X)
                                     \qquad(d=3).
 \end{aligned}                                                     \tag{2}
$$

## 非对角行只留下零点导数

令 $t=d+y$，$H_X(t)=t^{-6}f(\sigma_{-\log(t/3)}X)$。第一行配第二行时，除行标 $\sigma$ 外的非对角主项为
$$
              -729\, y_+^3(d-y)^2 H_X(d+y),\qquad
              y_+=\max(y,0).
$$
在 $y\le0$ 上约定直接取零。$H_X$ 在正轴上光滑，所有固定紧片上各阶导数一致有界。由 08 [单条解析性](../../20261211-ising-c4-08-even-spectrum/permutation.md#正则性)及 $f(\sigma_{-\log s}X)=s^3 F_X(s,s,s)$ 即得。第一槽共轭后，两槽均为 $(-\partial+iv)^4$，而 $iv$ 作用在 $e^{iyv}$ 上对应 $\partial_y$。故需对上式作 $(\partial_y-\partial_d)^8$。以 $(t,y)$ 为变量，这恰为固定 $t$ 的第八次 $y$ 导数，且
$$
  (\partial_y-\partial_d)^8
            \big(y_+^3(d-y)^2 H_X(d+y)\big)
     =6t^2H_X(t)\delta_0^{(4)}(y)
         -96tH_X(t)\delta_0^{(3)}(y)
         +480H_X(t)\delta_0^{(2)}(y).                              \tag{3}
$$
这是因 $y_+^3(t-2y)^2=t^2 y_+^3-4t y_+^4+4 y_+^5$。右边回到固定 $d$ 时必须保留 $t=d+y$，即导数也作用到 $H_X$。

置 $G(y)=\widehat{|\chi|^2}(y)$，$G(0)=1$，$G''(0)=-m_2$，$G^{(4)}(0)=m_4$，奇阶在零处消失。用 $G$ 测试 (3)，除以 $6$ 后得
$$
 \begin{aligned}
     &m_4 d^2 H_X
       -m_2\left[6(d^2 H_X)''+48(d H_X)'+80 H_X\right]\\
     &\hspace{28mm}+(d^2 H_X)^{(4)}+16(d H_X)^{(3)}+80 H_X'' ,
 \end{aligned}
$$
此处均在 $d$ 取值。令 $D=d\partial_d$，记
$$
   P(z)=(z-6)(z-7)(z^2+7z+20)-u(6z^2-6z-40)+w.
$$
将 $H_X(d)=d^{-6}f(\sigma_{-\log(d/3)}X)$ 代入，上式于 $d=3$ 正好为
$$
            \left.d^{-8}P(D) f(\sigma_{-\log(d/3)}X)\right|_{d=3}.
$$
例如不含矩的多项式在 $H_X$ 上为 $D(D-1)(D^2+19D+98)$，提出 $d^{-6}$ 后以 $D-6$ 替换 $D$。令 $\partial$ 表沿 $\sigma_s$ 的导数。把 $-729\sigma$、$6$ 和 Fourier 因子 $1/(2\pi)$ 乘回，非对角每一行均给
$$
                -\frac{48}{\pi d^8}\,\sigma c_* P(-\partial)f(X)
                                  \qquad(d=3).
$$
两行互为共轭，所求值为实数。与 (2) 合并，由原测试非负，
$$
         \sigma c_* P(-\partial) f(X)
                        \le P(0)a(X)+ C_{\chi,\theta}W(X)^\theta .
                                                                    \tag{4}
$$

## 选择四个实根

存在一枚固定的 $\chi$ 使 $P$ 有四个互异实根 $\rho_j$，且 $|\rho_j|>1$。先选实偶、范数一、Fourier 变换光滑紧支的 $\chi_0$，使
$$
                       1\le \kappa=m_4(\chi_0)/m_2(\chi_0)^2<9.
$$
例如以任一固定非零实偶带限 Schwartz 窗分别平移到 $\pm L$ 后相加并归一，二、四矩分别渐近于 $L^2,L^4$。交叉项用 Schwartz 尾控制。再将 $\chi_0$ 作保持二次范数的展宽，使 $u$ 任意大，$w=\kappa u^2$。此时
$$
              u^{-2}P(\sqrt u\,z)\longrightarrow z^4-6z^2+\kappa.
$$
右边有四个非零单实根，分别在每个根两侧取符号相反的一对小区间端点。取充分大的固定 $u$，中值定理给所求根。此后不再对 $\chi$ 或 $u$ 取极限。

## 沿伸缩反演

有 $P(-\partial)/P(0)=\prod_{j=1}^4(1+\partial/\rho_j)$。对实 $\rho\ne0$，置
$$
             (K_\rho g)(X)=\int_0^\infty e^{-s}
                                        g(\sigma_{-s/\rho}X)ds .
$$
它保持正性和常数。对有界且沿流一阶导数有界的函数有 $K_\rho(1+\partial/\rho)g=g$，直接分部积分。$f$ 的各固定阶导数有统一上盖，因为只需在 $s=1$ 对 $s^3 F_X(s,s,s)$ 求导。置 $\mathscr K=\prod_j K_{\rho_j}$，对 (4) 应用此正算子，得
$$
       \sigma c_* f(X)\le (\mathscr K a)(X)
                                      + C (\mathscr K W^\theta)(X).
$$
按[包络 (3)–(4)](weight.md#逐条切线的包络)，
$$
    W(\sigma_s X)\le C e^{\delta |s|} W(X),\qquad
    |a(\sigma_s X)-a(X)|\le C |s| e^{\delta |s|} W(X).
$$
由 $\min_j|\rho_j|>1>\delta$，$\mathscr K W^\theta\le C W^\theta$，$|\mathscr K a-a|\le C W$。$W$ 有界。两符号合并即得 (1)。

## 回到总质量可无穷的测度

仅此节取[小幂 (1)](weight.md)的候选上游。取 $r<\theta<1$。则
$$
 \boxed{\quad
   (a-\sigma c_* f)_-\in L^1(m),\qquad
    \lim_h(A_h-\sigma c_* C_h)=\int_S(a-\sigma c_* f)dm
                           \in\mathbb R\cup\{+\infty\}.
   \quad}                                                          \tag{5}
$$
负部由 (1) 控制，正部用 Fatou 或支配收敛即可。这里 $0\le h\le1$ 且逐点趋一，不要求平衡窗。若 (5) 右端有限，[两行稿 (6)](bound.md)中的 $m_\sigma$ 即为此实数。未证明任一符号的正部可积，亦未由位置核的正性消去 $B$。
