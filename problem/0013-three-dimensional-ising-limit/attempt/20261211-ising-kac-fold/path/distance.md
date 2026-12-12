# 一枚平均距离波的临界质量带排除内段缺陷

Lacia，2026-12-12 UTC。逐条实际磁切线使用 02 [无原子 (1)](../../20261211-ising-c4-02-entropy/infinite/exclude.md) 在[当前全扇区前提](../../20261211-ising-c4-02-entropy/infinite/scope.md)下的版本，并采用 06 [位置乘子的闭性](../../20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)、[调和质量](../../20261211-c4-06-exterior-response/invariant/transport.md#精确的输入)、t16w [穿孔 (1)–(2)](../../20261211-conformal-locality/marginal/puncture.md)及各自候选上游。这里的秩均匀性与 02 [累积概率](../../20261211-ising-c4-02-entropy/front/quantile.md)相同。只用质量平方的型。在 06 [同号环核](../../20261211-c4-06-exterior-response/invariant/annulus.md) 的目标下可以只看两团管内的近距概率，从而不需极点系数与一分离。

## 结论

固定一枚切线 $X$，令 $M$ 为内部质量，$m_q=\sqrt{K_X(1/q)/q}$，正长度上的调和应力迹 $Z$ 的平方给内部位置概率 $p$ 的测度 $\tau$。固定光滑紧支窗 $0\le\theta\le1$ 于 $(0,\infty)$，在非空开段 $I\Subset(0,\infty)$ 上取一。定义
$$
       F=\iint\theta(x)\theta(z)|x-z|\,dp(x)dp(z),\qquad v=FZ .
$$
有 $v\in\operatorname{Dom} M$。若
$$
 \boxed{\quad
        \lim_{q=2^n\to\infty}
          q m_q^2\,\|\mathbf1_{[q,2q)}(M)v\|=0 ,
       \quad}                                                       \tag{1}
$$
则该切线的线段内段缺陷恒为零。特别 $\beta<3/4$ 是滑动磁上幂时，$v\in\operatorname{Dom}M^{2\beta}$ 即可。若在每条实际切线上各有一个这样的窗满足 (1)，由 t16w [整场选择](../../20261211-conformal-locality/light/selection.md) 得 Comparator C。也可只在[原格回归稿 (1)](return.md) 指定的 $m$ 几乎处处要求。

更局部地，固定 $0\le\chi\le1$ 光滑紧支于 $I$，$a=p(\chi)$，取 $B=b(a)$，$b$ 为 $[0,1]$ 值的光滑截断，支在 $a>c$ 并在 $a\ge 2c$ 取一。令 $u=S_e$，按 t16w [调和迹输入](../../20261211-conformal-locality/marginal/transport.md) 取 $e$ 足够小，使 $a\ge c$ 的邻域上 $u=-2Z$、$M^2 u=0$。这可由 $\Lambda^2=p(x^2)\ge a\inf_I x^2$ 实现。将 (1) 中 $v$ 换成 $Fu$ 或 $BFu$，并在 $\chi=1$ 的内段中允许某个权超过 $2c$ 的匹配右位置，也得同一结论。尚未证明上述任一质量带上盖。

## 秩给出不退化的梯度

对位置概率的函数用 $\Gamma$ 表质量平方的半个双对易子。$F$ 的变分关于位置的导数为
$$
       d_F(x)=2\theta'(x)\int\theta(z)|x-z|dp(z)
                    +2\theta(x)\int\theta(z)\operatorname{sgn}(x-z)dp(z) .
$$
它有共同上盖。在 $I$ 上是 $4p(I\cap(-\infty,x))$ 加一枚只依赖 $p$ 的常数。因 $p$ 无原子，在 $I$ 中条件取样时 $p(I\cap(-\infty,x))$ 在 $[0,p(I)]$ 均匀。用条件方差得
$$
 \boxed{\qquad
              \Gamma(F)=\operatorname{Var}_p d_F
                           \ \ge\ \tfrac43\,p(I)^3 .
       \qquad}                                                      \tag{2}
$$
$p(I)=0$ 时按零下盖。即使 $I$ 内所有质量都压在极短开段内，下界仍只读总概率。

具体可先以 $\sqrt{(x-z)^2+\epsilon^2}-\epsilon$ 代替距离，紧盒上对核及一阶导数作分离逼近。导数一致有界，趋于上式（对角取零），由所引乘法与闭性给出质量图极限。对 $Z$ 直接用调和质量式，因 $F^2+ p(|d_F|^2)\le C p(\operatorname{supp}\theta)$，后者对 $\tau$ 可积。也可先以 $S_e$ 为输入，再对 $Z$ 的正长度解释作此一步。无原子只在秩给出的 (2) 中需要，不能从原子的边际位置无点质量代替逐份的无原子。

## 截去小距离

先对普通向量 $u$，记
$$
       P(h)=\int B^2\mathbf1_{\{F<h\}}d\tau,\qquad
                       w_h=B(h-F)_+ u .
$$
可先避开 $\tau$ 限在 $a\ge c$ 时的 $F$ 原子层，并用光滑截断逼近正部；因该限制有限，最后用单调性即可覆盖全部 $h$。在 $B$ 及其导数支撑上，对任意所用乘子 $P,Q$，调和输入给
$$
 \Re\langle M(Pu),M(Qu)\rangle
     =\Re\langle M^2u,PQ u\rangle+
                  \langle u,\Gamma(P,Q)u\rangle
     =4\int\Gamma(P,Q)d\tau
$$
于第一项因局部支撑消失的情形。取 $w_h$ 的平方，$\Gamma(B)$ 与 $\Gamma(F)$ 均有界，故
$$
       \|w_h\|\le 2h\sqrt{P(h)},\qquad
       \|M w_h\|\le C(\sqrt{P(h)}+h).
$$
再取 $v_*=BFu$。在 $F<h$ 上，
$$
 \Gamma(BF,B(h-F))
       =-B^2\Gamma(F)+(h-2F)B\Gamma(B,F)+F(h-F)\Gamma(B).
$$
由 (2) 和 Cauchy 得
$$
        P(h)\ \le\
             C\big(|\langle M v_*, M w_h\rangle|+h^2\big).
                                                                    \tag{3}
$$
这里 $h\sqrt{P(h)}$ 已按 Young 吸收。若 $v_*=Fu$，将 $w_h$ 换成 $B^2(h-F)_+u$。这时主项相同，余项只有 $2B(h-F)\Gamma(B,F)$，两份范数和 (3) 仍成立。对 $v=FZ$ 用 $w_h=B^2(h-F)_+ Z$，按调和式直接极化，常数四换成一即可。

取 $q\asymp 1/h$，将配对在 $M=q$ 处分开，令
$$
       L_v(q)=q^{-1}\|\mathbf1_{M\le q} M^2 v\|
                             +\|\mathbf1_{M>q} Mv\| .
$$
三种版本均给
$$
 \boxed{\qquad P(h)\le C\big(L_v(q)^2+h^2\big)
                         \qquad(q\asymp 1/h).\qquad}                \tag{4}
$$
确实低段两份质量都放第一槽，乘第二槽的普通范数，高段各留一份。对 $\sqrt{P(h)}L_v(q)$ 再作一次 Young。遇到原子层可先取 $h'>h$ 充分近，使用同一 $q$。

由滑动幂，取 $\delta_-=\alpha-1/2>0,\ \delta_+=\beta-1/2<1/4$，$t\ge s>0$ 时
$$
          C^{-1}(t/s)^{\delta_-}\le m_t/m_s
                                  \le C(t/s)^{\delta_+}.
$$
故 (1) 给 $m_q^2 L_v(q)\to0$。低带 $M\asymp k\le q$ 的二幂贡献至多为常数乘 $(k/q)^{1-2\delta_+}$ 和 (1) 的第 $k$ 带数值之积，$M<1$ 可直接估计。高带类似，因子为 $(q/k)^{2\delta_-}$，两边可和。于是 (4) 给 $P(h)=o(m_{1/h}^{-4})$。

## 到两团管

令 $\rho=p(\Lambda\,\cdot)$，$\rho_t$ 为质心零、方差一且右点权 $t$ 的两点概率。在 $I$ 内取更小的 $\chi=1$ 开段和 $0<2c<1$，选开盒 $L\Subset(0,\infty),\,U\Subset(2c,1)$，使右位置 $\lambda\sqrt{(1-t)/t}$ 在该段内部，保留固定余量。若先固定 $\chi,c$，只需题首所说的匹配余量。若 $\Lambda\in L,\ \inf_{t\in U}W_2(\rho,\rho_t)<h$，则 $p$ 与匹配的两点概率的 $W_1$ 距离至多 $C h$。$\chi$ 与定义 $F$ 的紧支两点核均 Lipschitz，后者对匹配两点概率的积分恰为零，因为另一点在负侧。故 $B=1,\ F\le C h$。于是 t16w [两团量](../../20261211-conformal-locality/marginal/capture.md#一组固定的测试) 满足
$$
            m_*(h)\le P(2C h)=o(m_{1/h}^{-4}) .
$$
由穿孔 (2) 得内段恒为零，证明结论。这里检验右团整体的近距事件；没有由 (4) 推出未加两团限制时任意两枚样本的近距上盖。
