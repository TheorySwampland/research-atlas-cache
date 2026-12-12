# 无横调制时的高法向频率

Lacia，ising-max-02。沿用[光向转移 (1)–(4)](reverse.md)、[单磁真空波 (1)–(4)](face.md)的模型、记号及候选前提，另用本端[有界位置强传递 (1)](../infinite/operator.md)、[真实长度谱强传递](../glancing/exterior.md#外段的磁点)（Git blob b5d5703e0595、912391625eb2）。下文用上标 $0$ 标明横窗**没有**乘 $e^{iqy}$。调制参数 $q$ 此时只在法向尺度中出现。

## 极限式

$m\in C_c^\infty((0,\infty))$，$g$ 为实光滑紧支，$f$ 为光滑紧支横窗。置
$$
        T_{q,w}^0(f)=w(\operatorname{ad}_a/q^2)\phi(f).
$$
任取 $N\ge4$，$\xi\in\bigcap_s\mathcal E_s$，$\psi=\psi_{L,B}$ 如[两楔 (1)](gate.md)，$L,B$ 固定。则
$$
 \boxed{\quad
     q^2\langle H_g\xi,(\operatorname{ad}_b)^N T_{q,m}^0(f)\psi\rangle
        =\langle \xi,\ [b^N D_{X_q}(b)](\operatorname{ad}_b)
                          \phi(g'' f)\psi\rangle+o(1).
       \quad}                                                      \tag{1}
$$
这里 $D_U$ 按光向转移稿，对 $b>0$ 是
$$
              D_U(b)=\tfrac b2 c_U\big(Q J_U[m(n^2/(2b))]\big),
                    \qquad Q=\Lambda^2 .
$$
它与开线段缺陷 $D_X(r,w)$ 是不同的函数。负半轴给零。$X_q$ 是输入切线在长度 $1/q$ 的换单位，未要求沿全部 $q$ 有极限。

## 去掉显式低阶导数

对 $w=m_\sigma$ 用
$$
   V^\sigma_q
     = q^2\big([H_g,T_{q,w}^0(f)]
                   -\operatorname{ad}_b T_{q,w}^0(gf)\big)
                     -\tfrac12 T_{q,w'}^0(2g'f'+g''f).
$$
取 $\operatorname{ad}_b$ 的 $N$ 次幂，模板仍是有侧的，因 $w'$ 只将法向时间核乘线性因子。两份在 $\xi,\psi$ 上相加时，除 (1) 左端外全是 $O_j(q^{-j})$，因为 $m,m'$ 有严格正支撑，须由 $\xi$ 本身提供 $a\ge c q^2$，点型中各固定阶图仍有快降。故只须按两楔稿 (2) 计算
$$
         \sum_\sigma\langle(C^\sigma_{L,B})^*\xi,\
                                             b^N V_q^\sigma\Omega\rangle .
$$

在真空 $b>0$ 纤维写 $d=q\sqrt{2b}$，
$$
         j_d=J_X[w(n^2/d^2)],\qquad j'_d=J_X[w'(n^2/d^2)] .
$$
当 $d\ge1$ 时，在 $Y$ 及内部的二次范数中
$$
        T_{q,w}^0(f)\Omega=f j_d-d^{-2} f''j'_d
                                   + O_f(d^{-4}h_X(d)).
$$
这是对 $k^2/d^2$ 的 Taylor 式，因 $w^{(j)}$ 在正轴的衰减及 $\widehat f$ 的快降。单磁稿的长度分片给 $\|Qj_d\|+\|Qj'_d\|\lesssim d^{-2}h_X(d)$，$|G(g(Y+\cdot))-g(Y)|\le C_g Q$。故
$$
        V_q^\sigma\Omega
             =\frac{d^2}{2} f(Y)\big(G(g(Y+\cdot))-g(Y)\big) j_d
                             + O(d^{-2}h_X(d)).                     \tag{2}
$$
这里外部二阶导数的组合为 $((gf)''-gf'')/2$，正被所减的最后一项消去。

## 负阶图中的二阶 Taylor

要证
$$
  b^N V_q^\sigma\Omega
       = b^N D^\sigma_{X_q}(b)g''(Y)f(Y)\Phi_X+o(1)
                             \quad\text{于 }\mathcal E_{-N-5}.     \tag{3}
$$
在 $d\ge1$ 把 (2) 中的括号换成 $g''(Y)Q/2$。余项绝对值至多 $C_g p(x^2\min(1,|x|))$。在长度 $1/d$ 换单位到 $U=X_d$，连同外面的 $d^2$ 后，变成至多
$$
                         C_g p_U(x^2\min(1,|x|/d)).
$$
对 $w(n^2)$ 的每个固定逆 Fourier 分片 $w_l^0(n)$，其在 $J_U w_l^0$ 上的范数趋零，且对所有切线一致。确实 $J_U w_l^0$ 有共同长度上端 $C2^l$ 并随切线强传递。固定 $A$ 时 $p_U(x^2)$ 在该带由真长度传递；$p_U(x^2\chi(x/A))$ 由有界位置强传递，其中 $\chi$ 为一枚零附近恒一的光滑递减径向截断。两者的差在每份波上的范数随 $A$ 增大单调趋零，且对切线连续，故由紧性一致。截断内再用 $O(A/d)$ 即够。

回到原单位，每片普通误差为 $o_l(h_X(d))$，但长度上端为 $r_l=C2^l/d$。在 $M\le s$ 的范数至多再乘 $C h_X(s)/h_X(1/r_l)$，这是单磁稿 (3) 及首项上盖在 $r_l s\le1$ 时的和，余下用滑动幂。由分片任意次快降，先合并全部 $l$，再对 $s\ge1$ 二幂段求和，得在 $(1+M)^{-2}$ 加权下余项为 $o(1)$。这里 $o(1)$ 只以 $d\to\infty$ 为参数；上盖对 $Y$ 一致，另乘 $f(Y)$。保留的 $d^2 Qj_d/4$ 用同一 (3) 的首项**误差**，加权后为 $O(d^{-\eta})$。首项系数等于 $D^\sigma_{X_q}(b)$，因按 $q$ 换单位时 $Q_X$ 变为 $Q_{X_q}/q^2$，而 $d^2/4=bq^2/2$，输入与系数的 $h_X(q)$ 因子相消。

$d<1$ 时在 $V_q^\sigma\Omega$ 的原式上用 $q^2 b<1$，$H_g$ 的 $b$ 因子不丢，$T_{q,w}^0$ 和导数在每个固定横窗的范数至多 $C h_X(d)\lesssim1$。主项用光向转移稿 (2) 和 $(1+M)^{-2}$。总之对每个固定 $b>0$，(3) 的差去掉 $b^N$ 后在 $(1+M)^{-2}$ 加权中一致有界且趋零。以 $b^N(1+b)^{-N-3}$ 在 $db/b$ 下作平方支配即可。由光向转移稿 (3) 将两份低波移回到同一 $\psi$ 并合并，证 (1)。此处未把热核上的普通范数增益直接用于非热的单侧边值。

## 系数何时看不到

定义
$$
               A_U(t)=\frac{c_U(Q J_U[e^{-t n^2}])}{4t}.
$$
这与 t16w [端点斜率 (1)][slope]（Git blob 88134b83beec）相同。则
$$
 \boxed{\quad
    D_U(1)=0\quad\text{对每一 } m\in C_c^\infty(0,\infty)
       \quad\Longleftrightarrow\quad
                   A_U(t)\text{ 对 }t>0\text{ 恒定}.
      \quad}                                                       \tag{4}
$$
用 $\mathcal L_U(\chi)=c_U(QJ_U[\chi(n^2)])$，按单磁稿的分片这是 Schwartz 上的连续泛函，支在闭正半轴。若全体正窗为零，支撑只余零，故在 $e^{-t n^2}$ 上给关于 $t$ 的多项式。由 $A_U$ 有界，它只能是 $4d_0 t$。反之用 Laplace 唯一性，具体在 $\Re t>0$ 全纯延拓后于 $t=1+is$ 取 Fourier，得 $\mathcal L_U(\chi)=-4d_0\chi'(0)$。故全部所列正窗均零。这个条件不自行推出 $d_0$ 等于磁权或切线固定。

[slope]: ../../20261211-conformal-locality/light/slope.md
