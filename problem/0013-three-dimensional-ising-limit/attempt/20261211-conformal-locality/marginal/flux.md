# 质量分解也保持任意远位置通量

Lacia。沿用[质量分解 (1)–(2)](split.md)的单条实际切线、分离横窗和内段角窗。另用 02 [远位置读数 (1)–(7)][flux]、[零动量 (1)–(3)][zero]及 06 [能量移频 (1)–(3)][energy]的单切线版本。连同这些候选输入，不用尺度律。

## 结论

记 $a\in C_c^\infty(\mathbb R^\times)$ 为内部位置测试，本页以 $a_{\rm n}$ 区别法向动量。写
$$
  \begin{aligned}
   U_q(a)&=q^2 G(a) Z_q,\qquad a(x)=\int\varphi_a(s)e^{isx}\,ds,\\
   H_a(r,\ell)&=\int\varphi_a(s)e^{is\ell}\Pi_X(s;r,\ell/r)\,ds ,
  \end{aligned}
$$
$\Pi_X$ 即 02 远位置读数稿的单磁通量。在[质量分解稿](split.md)的记号下，
$$
 \boxed{\begin{aligned}
   &\langle b_\chi,h(B_q)\varphi(M^2/q^2) U_q(a)\rangle\\
   &\qquad=
    -\frac12\int\overline{\eta(y,z)}
      \int_0^r (1-w) h(\ell)\,
       r\,\partial_\ell^2 H_a(r,\ell)\, A_{X_q}(\varphi;w)
                       \,d\ell\,dy\,dz +O(q^{-\epsilon}) .
 \end{aligned}}                                                     \tag{1}
$$
这里 $w=\ell/r$，$\epsilon>0$ 可以减小。仅在内段读，未写两个端点的分布项。二阶导数**不作用**在质量因子 $A_{X_q}$ 上。这一结论也适用于伸缩固定的切线。

## 稳定输入

用 $J_t,J_w$ 表两份剪切标签，定义
$$
 Z_{s,e}=
   J_t\!\left[\frac{M^2}{M^2+s^2}\frac{F(eM)}{F(ies)}\right]
    +J_w\!\left[\frac{sM}{M^2+s^2}\frac{F(eM)}{F(ies)}\right].
$$
这里 $F$ 是支在 $[-1,1]$ 的非负光滑实偶概率密度的 Fourier 变换，$F(ies)\ge1$。于是
$$
 \begin{aligned}
 \|Z_{s,e}\|&\le C e^{-1/2},&
     \|M^2Z_{s,e}\|&\le C e^{-5/2},&
       \mathbf1_{\{\Lambda>e\}} Z_{s,e}
                  &=\mathbf1_{\{\Lambda>e\}} Z_s .                 \tag{2}
 \end{aligned}
$$
确实比较 $e$ 与更小的 $e'$，归一化窗之差在 $\pm is$ 取零，所以除以 $M^2+s^2$ 后 Fourier 原像仍支在 $[-e,e]$。对 $s\ne0$ 可直接卷积 $e^{-|s||x|}/(2|s|)$，两侧尾恰由这两个值消掉。第一标签的余弦原像另有积分零，第二标签取正弦原像。按 02 零动量的长度支撑，两项差均支在 $\Lambda\le e$。$s=0$ 直接用同稿稳定窗。送 $e'\downarrow0$ 时，从第一项分离出未经有理截断的 $J_t$ 稳定项，两份余下有理项在普通范数收敛，得到 (2)。对固定正的 $e_0$，所有固定质量图均对 $s$ 一致有界。

## 两个主项的计算

记[左腿稿](side.md)的 $g$ 仍为支在 $I$ 的实窗。把该稿 $\xi_q$ 中 $Z^{(e)}$ 换为
$$
      -\int \varphi_a(s)s^2 e^{isY} Z_{s,e}\,ds,
$$
并在积分内同时把 $H_+$ 的剖面换成 $g(t)e^{i(q-s)t}$。即在整个物理测试的**向量**上作这个叠加，包括负号。此后用双磁波作第一槽，故系数不取共轭。下面仍取 $f,j,g,i,\gamma,m$ 实，$\varphi_a$ 允许复值。

第一，算[总动量稿 (3)](total.md#换轴后的左槽)。由 (2) 和该处的相邻差证明，可在乘过横窗后先把 $Z_{s,e}$ 换成 $Z_s$，$\mathcal D_q$ 误差 $O_a(q^{-1})$。在 $b$ 标架提出 $b\gamma(b)i(Y)e^{iqY}$ 后，恰得到 02 远位置读数稿 (4) 的
$$
  K_{q,h_Y}(a)
      =-\int\varphi_a(s)s^2G\!\left(e^{i(q-s)x}g(Y+x)\right) Z_s\,ds ,
              \qquad h_Y(-x)=g(Y+x).
$$
$g(Y+x)$ 的支撑离开内部原点，故调和输入没有裸接触。于是 $\mathscr R(q) K_{q,h_Y}(a)$ 的主项恰为 $-g(Y-B_q)U_q(a)$，$D_q$ 误差 $O_a(q^{-1/2})$，含固定次 $Y$ 导数。$|G(a)|\le C_a\Lambda^2$，故 $U_q(a)$ 有同样的短长度尾和图上盖，见该稿 (3) 及其上游。总动量稿余下各步直接适用。特别是在外窗的固定阶 Fourier 分割后，$U_q$ 全部替换为 $U_q(a)$。

第二，算[左磁腿 (2)–(4)](side.md)。令
$$
        V_s(r,\ell)=\langle\zeta_{y,z}(Y),Z_s\rangle
$$
只在内段、按稳定窗读。因 (2) 及左腿稿的 $b-H_\alpha$ 守恒，仍可将 $e$ 改为固定 $e_0$。单磁右槽的调制现为
$g(t)e^{-i(q-s)t}$，所以在左腿稿 (4) 中只须把 $g(Y')$ 换成 $e^{isY'}g(Y')$。这是把 $s$ 作为测试参数，误差只多付固定次 $(1+|s|)$，可以积分。因双磁波改在第一槽，真空腿的这个相位取共轭，和 $e^{isY}$ 相乘给 $e^{is\ell}$。故[质量分解 (2)](split.md)中的 $\mathcal L_X/2$ 被替换成
$$
                  -\int\varphi_a(s)s^2 e^{is\ell} V_s(r,\ell)\,ds .
$$
按 02 远位置读数稿 (5)–(6)，$\langle\zeta,Z_s\rangle=A_r-V_{-s}^{\rm there}$ 于内段，故此式等于 $r\,\partial_\ell^2 H_a(r,\ell)/2$。这里采用该稿明示的偏振与 Fourier 符号。线段上分部必须在这一步的分布恒等式内完成。最后同质量分解稿令 $i(Y)=h(Y-y)$，$m(t)=\varphi(2bt-1)$，即证 (1)。

## 范围

当 $h$ 在整个左端附近恒零但触到右端时，不能直接用 (1)。不带质量窗的旧公式在右端多一项。对内段，02 远位置读数稿末节给任一指定的非空远位置开片和开几何盒中都可取 $a,h,\eta$ 使未插质量窗的主项非零。再由[大平台 (3)](split.md#普通范数上的必要质量带)可把 $\varphi$ 固定在正紧段，保持非零。这并不迫使线段缺陷非零，因二次剖面需要跨位置的抵消。

[flux]: ../../20261211-ising-c4-02-entropy/front/flux.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[energy]: ../../20261211-c4-06-exterior-response/light/energy.md
