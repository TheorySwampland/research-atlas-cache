# 沿面窗的正则水平集计算全部几何零点的上盖

沿用[高度图稿 (1)–(4)](graph.md)。$D\subset\mathbb R^2$ 含非零实光滑紧支面窗 $f$ 的支撑，$q$ 在其邻域光滑，且 $\nabla q$ 在 $\operatorname{supp}f$ 上无零点。记 $L=\operatorname{Lip}_D(q)>0$、$\Gamma_s=\{x:q(x)=s\}$，$d\sigma_s$ 为弧长。只在 $f$ 的支撑附近使用该曲线。令
$$
   J(v)=\int_\mathbb R K_X(\sqrt{|v|^2+u^2})\,du,\qquad
   I_q(f)=L\int_{\mathbb R} ds\iint_{\Gamma_s\times\Gamma_s}
              J(x-y)\frac{f(x)f(y)}{|\nabla q(x)||\nabla q(y)|}
                                  d\sigma_s(x)d\sigma_s(y).
$$
该数非负，改 $q$ 为任意非恒定的仿射重标不影响它。$q(x)=x_1$ 时为[单轴稿](clock.md)的 $I(f)$。

## 正则水平集

写 $M_q(z)=E\exp(i X_{zq}(f))$ 在实 $z$ 的值，延拓后用[高度图式 (3)](graph.md)记 $M_q(z)=P_q(\sqrt{1+L^2z^2})$。有
$$
   \lim_{r\to+\infty}r\,E X_{rq}(f)^2=I_q(f)/L,\qquad
             \lim_{w\to+\infty}w(1-P_q(w))=I_q(f)/2 .              \tag{1}
$$
因此 $P_q$ 的非负实部变换及其零点满足[单轴稿 (1)–(3)](clock.md)，右端 $I(f)$ 改为 $I_q(f)$。特别地
$$
 \boxed{\quad
   \sum_{P_q(\zeta)=0,\ \Re\zeta>0} \Re\zeta
            \le\frac14 I_q(f),\qquad
      \frac{1-E e^{i X_0(f)}}{1+E e^{i X_0(f)}}\le\frac14 I_q(f).
   \quad}                                                          \tag{2}
$$
计重数。对非零 $f$ 若有 $P_q(1)=-1$，则模原理与 (1) 矛盾，故第二个分母严格正。对 $\epsilon f$ 在零处展开，另得
$$
                        E X_0(f)^2\le I_q(f).                       \tag{3}
$$
(2) 后项与 (3) 都可对任意允许的 $q$ 取下确界。对于点态的姿态比较，权保持同一张 $f$，没有逐个选取不同的磁单位。

## 证明

以有限分割把第二个位置 $y$ 限制到可用坐标 $(s,t)=(q(y),e\cdot y)$ 的小片，$e$ 为该片中的一个固定单位向量。写逆映射 $y=y(s,t)$，Jacobian 绝对值为 $a(s,t)$。令 $\chi$ 为支在该片内的分割函数。计算 (1) 第一式左侧中这一片的贡献，代换 $u=r(s-q(x))$，得
$$
    \int dx\,dt\,du\ f(x)\,(\chi f)(y(s,t))a(s,t)
          K_X\!\left(\sqrt{|x-y(s,t)|^2+u^2}\right),
             \qquad s=q(x)+u/r .
$$
坐标片外取零。所有空间因子支撑有界，$|x-y|\ge|t-e\cdot x|$。所以 $|u|\ge1$ 时由 $C |u|^{-2\alpha}$ 支配，$|u|\le1$ 时由 $C(1+[(t-e\cdot x)^2+u^2]^{-\beta})$ 支配，两者均可积。送 $r\to\infty$，先在 $y$ 的水平集上还原 $\sum\chi a(s,t)dt=d\sigma_s/|\nabla q|$ 的积分，再将 $x$ 用同一类水平坐标分解，即得第一式并证明绝对可积性。

将 $f$ 换成绝对值仍给相同极限及有界性。Wick 使四阶矩为 $O(r^{-2})$，故 $r(1-M_q(r))\to I_q(f)/(2L)$。由 $\sqrt{1+L^2r^2}/r\to L$ 得第二式。现在 (2) 用半平面上的 Cayley 变换和逐个剥零即可。

当 $f$ 的磁荷因高阶有号项相消时，(3) 仍要求这一预算至少支付磁窗的线性方差。因而仅在一条窗上改选 $q$，通常不足以消去[主端阵列](../zero/array.md)各局部窗累积的方差费用。
