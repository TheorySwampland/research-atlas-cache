# 空环内腿预解的双侧列制备

Lacia。沿用 03 [正规空环 (1)–(4)][ring]、[内盘列 (2) 前][disk]、[共同代表 (1)–(2)][common]、[近端预解 (1) 后][near]及各自的候选前提。以 $\mathcal C z=[C_i z_i]$ 记空环收缩给出的等距，预选表对物理平移闭合。第一腿是内盘，第二腿作辅助空间 $\mathcal K_i$。$a_1,b_1$ 为第一腿原单位动量，$a_\Sigma,b_\Sigma$ 为总动量。取宏观单位 $(u,v/R_i^2,y/R_i)$，$R_i$ 为[中央纵窗](central.md)的整数。若空环所取倍率与此比值趋一，以下稍宽的包含不变。

## 先在两方向各取一次内盘列

令 $Y=\mathcal C z$，$Y_i=C_i z_i$。有一致有界的列算子 $A_{\pm,i}:\mathcal H_i\to\mathcal H_i\otimes\mathcal K_i$，满足
$$
 \boxed{\begin{gathered}
     Y_i=A_{\pm,i}\Omega_i+o_\omega(1),\\
   A_{+,i}\text{ 的分量在 }\mathcal M_i\{u<0,\ v>-R_i^2\},\\
   A_{-,i}\text{ 的分量在 }\mathcal M_i\{u>0,\ v<R_i^2\}.
 \end{gathered}}                                                    \tag{1}
$$
列范数是整个算子的范数。对 $e^{2ia}z$ 用内盘列的构造，第一腿支在原点宏观半径 $1/4$ 的菱形内。其输入条件仅为波靠近只读第一腿小内盘、系数在第二腿的向量值函数，正是空环分腿的定义。按空环稿 (4)，将两份输出同时沿 $u$ 平移 $-2$ 即得到 $Y_i$ 至普通误差。第一腿对列算子作平移共轭，第二腿的平移仅在值域中作酉变换。这给正号列，负号列从 $e^{-2ia}z$ 取得。如此只用宏观纵退量，不需要在输入端具有原列的两份整楔制备。

两侧可换成相同的真空腿 $y_i$。具体记两个退楔代数为 $M_R,M_L$，$M_R'\subset M_L$。令 $x=A_+\Omega,\ y=A_-\Omega$，在 $M_R'$（第二腿张恒等）上取对应正泛函 $\psi,\phi$。选择共同上盖 $\chi=\psi+(\phi-\psi)_+$。在第一腿的标准形上取正代表 $w_\chi,w_\psi$。由 $\psi\le\chi$ 及反射，两者在 $M_R$ 上也有同序，故存在收缩 $D\in M_R'$ 使 $D w_\chi=w_\psi$。由 $\phi\le\chi$ 有从第一腿到双腿的收缩列 $E$，交织 $M_R'$ 且 $Ew_\chi=y$，证明是在 $M_R'w_\chi$ 上取 $B w_\chi\mapsto(B\otimes1)y$ 再补零。因此
$$
     y'=(D\otimes1)y=Ew_\psi,\qquad
       \|y'-y\|\le\|w_\psi-w_\chi\|\le\|\psi-\phi\|^{1/2}.
$$
它仍有 $M_L$ 的列制备，在 $M_R'$ 的正泛函受 $\psi\le\|A_+\|^2\omega$ 支配，故也有 $M_R$ 的列制备。两列上盖不增。这是共同代表稿 (1) 的矩阵列版本。

## 图逼近

写
$$
      A_i'=H_{1,i,g_{K,R_i}},\qquad
      w_i=(\lambda+A_i')^{-1}Y_i,\qquad K\ge1,\quad \lambda>0 .
$$
$A_i'$ 是第一腿真实有限横荷，不是横位置测量的超积二次矩。$w_i$ 在总物理能量上谱紧。给定 $\epsilon>0$ 可以同时找到两列 $V_{\pm,i}$，保持 (1) 的区域，满足
$$
 \boxed{\begin{gathered}
    \eta_i=V_{+,i}\Omega_i=V_{-,i}\Omega_i,\qquad
       \limsup_\omega\|(1+A_i')(\eta_i-w_i)\|\le\epsilon,\\
    \sup_i \|\partial_{u,v}^\alpha
           (U_{\Sigma,i}(u,v)V_{\pm,i}U_{1,i}(u,v)^*)|_{(0,0)}\|
                                  \le C_{\epsilon,\alpha}<\infty .
 \end{gathered}}                                                    \tag{2}
$$
常数还可依赖固定的 $\lambda,K,Y$。无须事先给 $Y_i$ 的 $A_i'$ 图上盖。

说明。输出两腿各自能量谱紧。$|g_{K,R}'|^2\le Cg_{K,R}$ 一致，故 $\sqrt{A_i'}$ 相对 $\cos(t\sqrt{a_1})$ 有共同有限速度。预解保持半阶图有共同界，亦可直接用化归到长一的相邻带的 Bernstein 交换估计。先对 $Y_i$ 截能量再撤，得 $w_i$ 谱紧，$A_i'w_i=Y_i-\lambda w_i$ 亦谱紧。
用上节同一 $y_i$ 作输入。将预解换为
$$
          p(A_i')P(p(A_i')),\qquad
          p(s)=(1+s^{1/4})^{-4},
$$
$P$ 为多项式。因 $1/((\lambda+s)p(s))$ 在 $[0,\infty]$ 连续，且 $p$ 严格单调，可使标量误差乘 $1+s$ 一致任意小。$p$ 的割面两岸在正轴取值相同，各有单侧可积逆 Fourier 核，见近端预解稿。因非负剖面酉在各自方向保持退楔，可对两列分别作共轭卷积，真空腿仍相同。$A'_i$ 只作用在第一腿。

再以[光滑核稿](core.md#保留交织的图逼近)所用的 $F(\delta a_1)F(\delta b_1)$ 作用于真空腿，对两列各用保持该楔的共轭方向，得第一腿的平移光滑性。这些滤波在 $1+A_i'$ 图上一致有界，且对 $w_i$ 在图上趋恒等。详细地，截到 $\sqrt{A_i'}\le L$ 后，$F(\delta a_1)$ 的余弦带宽给出共同的图上界；一般图有界列可直接用共同代表稿 (2) 的估计
$$
        \|[A_i',F(\delta a_1)]w_i\|
                \le C(\sqrt{\delta}\|\sqrt{A_i'}w_i\|
                                    +\delta\|w_i\|).
$$
这一步只用 $|g'|^2\le Cg$ 的传播，不依赖 $\|g\|_\infty$。其余差项由 $w_i,A_i'w_i$ 能量谱紧控制。$b_1$ 滤波直接对易。最后给第二腿乘一枚足够大的固定能量截断，按相同谱紧性仍可保误差。这样两列在总平移下的导数有界，列乘第二腿算子不扩大第一腿各分量的区域。先定滤波的小尺度及第二腿截断，再将多项式精度选得足够好，即得 (2)。

## 纵尾

以 $T_{R_i,D,i}'$ 为[中央窗](central.md)在第一腿的版本，第二腿张恒等。对于任意列 $t_i$ 具有共同的普通能量各阶图上界，有
$$
        \boxed{\quad
        |\langle (A_i'-T_{R_i,D,i}')\eta_i,t_i\rangle|
            \le C_{\epsilon,K,\lambda,Y}\,D^{-1/7}
                                \|(1+a_{\Sigma,i})^m t_i\| .
        \quad}                                                      \tag{3}
$$
$D\ge2$ 取二幂，$m$ 可取[中央稿 (1)](central.md)的同一充分大整数。在正纵尾，用 $\eta_i=V_{-,i}\Omega_i$，从 $u<0$ 作法向磨光。应力与该列各分量对易，因纵支在 $v\ge D R_i^2$。真空腿移到另一槽后，负图的代价由 (2) 及
$\|(1+a_{1,i})^m V_{-,i}^*t_i\|\le C\|(1+a_{\Sigma,i})^m t_i\|$
支付。负纵尾用另一份制备。按[宏观尾项 (5)–(6)][tilt]逐二幂求和。每一项先撤最远截断，原网全线荷就是 $A_i'$。无限列可先按第二腿基取有限行，再以列范数及其导数界传递，绝不付行数。这里第一腿的宏观纵动量未必紧，真空负图只读未换单位的 $a_1$。

[ring]: ../../20261211-ising-c4-03-even-channel/lane/ring.md
[disk]: ../../20261211-ising-c4-03-even-channel/cone/farpower.md
[common]: ../../20261211-ising-c4-03-even-channel/cone/common.md
[near]: ../../20261211-ising-c4-03-even-channel/cone/near.md
[tilt]: ../marginal/tilt.md
