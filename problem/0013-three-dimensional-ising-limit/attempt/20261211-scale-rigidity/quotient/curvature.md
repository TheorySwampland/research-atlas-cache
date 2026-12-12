# 首根处倒磁响应的完整二阶型

取任意实际磁切线 $X$ 和非负非零光滑紧支或 Schwartz 窗 $v$，定标 $F_X(v)=1$。使用[热磁商](pick.md)的 $M,H,E_2$。记
$$
 d=-DM(v)[v]>0,\quad n=-DM(v)/d,\quad p=H(v)/d>0,\quad
 a=-DH(v)/H(v),\qquad e=-E_2(v)/H(v)>0.
$$
$p$ 为 $J(t)=H(tv)/M(tv)$ 在 $1/(1-t)$ 前的系数。$n=DF_X(v)$ 先作单纯根分支的隐式微分。双线性型
$$
    C_v=-p\, D^2(M/H)(v)
         = n\otimes a+a\otimes n-\frac1d D^2 M(v)                  \tag{1}
$$
没有限制在首根的切平面上。候选输入为 c4-09 的[首根凸性][convex]、[三角式 (5)][triangle]和[严格切向曲率][strict]，本端[热插入严格性](../zero/strict.md)、[两盒估计](../response/addition.md)，以及 t13s 的[热读出 (2)–(3)][read]。

## 结论

对任意实光滑紧支窗 $u$ 和非负光滑紧支窗 $w,q$，
$$
 \begin{aligned}
     C_v(u,u)&\ge0,\qquad C_v(w,q)\ge0,\\
     C_v(u,u)=0&\quad\Longrightarrow\quad n(u)=0,\\
     C_v(u,u)&>0\qquad(0\ne u,\ |u|\le C v).
 \end{aligned}                                                      \tag{2}
$$
三式也适用于 Schwartz 窗。因而
$$
           \boxed{\qquad
             J(t)=\frac{p}{1-t}+c+O(1-t),\qquad
                               c=\tfrac12 p C_v(v,v)>0 .
           \qquad}                                                   \tag{3}
$$
若在固定探针归一的实际切线紧族中，以同一紧的非零非负窗族逐窗调到首根一，则 $c/p$ 的下界严格正。这未给出全形状上的统一余量。

## 远移后保留两种幂

取[热读出稿][read]的概率窗 $\phi$，令 $\rho_R=\tau_{Re_1}\phi$，$K_R$ 是轴距 $R$ 的磁二点，写
$$
        T_R=\mathcal L_X\big((X(\phi)^2-E X(\phi)^2)X(\rho_R)\big).
$$
该稿给 $T_R$ 与同列二臂比的量级相同。[严格热幂 (1)][wedge]给 $0<T_R\le C K_R R^{-\zeta}$。对固定 $u$，有
$$
 \begin{aligned}
 n(\rho_R)&=p K_R+o(T_R),&
 a(\rho_R)&= e T_R+o(T_R),\\
 D^2 M(v)[u,\rho_R]&=-DH(v)[u] K_R+o(T_R),&
 D^2 M(v)[\rho_R,\rho_R]&=O(T_R^2).
 \end{aligned}                                                       \tag{4}
$$
第一式是将 $\sin X(v)$ 与远端磁腿配对，第三式用 $X(u)\cos X(v)$ 代替。将[多盒式 (2)](../response/addition.md)第一行用于这两枚奇量和远磁窗即可，误差在热幂以下。第二式将 $\cos X(v)$ 作为中心化偶量代入[热读出 (2)][read]。第四式为[热秩一两端 (3)][rank]，在连续单位中用[热传递 (6)][heat]。各处 Schwartz 尾先截在半径 $R^\delta$ 内，其中 $\delta>0$ 固定充分小，[热读出稿][read]尾部证明给截断损失仅为 $R^{C\delta}$，保留一个严格幂。第四式若只作这样的单次截断，先得 $O(R^{C\delta} T_R^2)$；按二幂将截断差逐壳求和即可去掉这个损失。每一层的局部一次矩小于半径的任意逆幂，对热插入只多付固定幂，超过 $R/10$ 的尾项直接用 Wick。

代入 (1)，两个 $K_R$ 项完全消去，得到
$$
          C_v(u,\rho_R)= e\,n(u)T_R+o(T_R),\qquad
          C_v(\rho_R,\rho_R)=2pe K_R T_R(1+o(1)).                \tag{5}
$$
后式比 $n(\rho_R)^2$ 小一个严格幂。首式需要上游的绝对 $o(T_R)$，仅取远端磁首项的相对 $o(1)$ 不够。

## 把切向非负延到整个空间

若 $n(u)=0$，则 $C_v(u,u)=-D^2M(v)[u,u]/d$ 为 $F_X$ 沿 $u$ 的二阶导数，按[首根凸性][convex]非负。对紧支 $v$ 及有号 $u$，如果支撑外没有双侧正扰动，可先给 $v$ 加趋零的处处正窗再定标，并以新 $n$ 减去 $u$ 的法向分量。各导数连续，故此结论只用正锥上凸性。令
$$
                        u_R=u-\frac{n(u)}{n(\rho_R)}\rho_R .
$$
按 (4)–(5)，$0\le C_v(u_R,u_R)\to C_v(u,u)$。若 $C_v(u,u)=0$，非负型的 Cauchy–Schwarz 给所有 $C_v(u,\rho_R)=0$，由 (5) 的首式及 $e>0$ 得 $n(u)=0$。对 $|u|\le C v$ 的非零切向再用[严格首根曲率 (1)][strict]即得正定。沿 $u=v$ 展开 $M/H$ 的倒数给 (3)。

剩余的逐项非负性来自[首根三角式 (5)][triangle]。先在有限自由盒上把 $v$ 的格胞窗调至各自首根。将三槽分别用 $w,\rho_R,q$ 的非负权积分。因三槽的乘积单位一致，先固定 $R$ 传至切线得到
$$
 n(q)D^2M(v)[w,\rho_R]+n(w)D^2M(v)[q,\rho_R]
                   \ge n(\rho_R)D^2 M(v)[w,q] .
$$
这里可固定格距选足够大的自由盒，对固定磁窗作整函数逼近，随后取格极限，根按单纯性传递。除以 $d n(\rho_R)$，由 (4) 取极限即得 $C_v(w,q)\ge0$。这与正半定性是不同的结论。

## 两条切线的局部极值

采用[首根接触 (1)](../zero/contact.md)的条件，即在共同处处正窗 $v$ 两边首根都为一，且所有实紧支方向上在零点附近 $F_X\le F_Y$。则
$$
                C_v^X\preceq C_v^Y,\qquad
                           c_X/p_X\le c_Y/p_Y .                    \tag{6}
$$
确实两边 $n$ 相同，切超平面上由二阶导数的序得到比较，再在两边用**同一个** $u_R$ 退去远标。若 $v$ 非紧支，测试 $u=v$ 可在所得二次型序中用截断逼近。若等号在某枚 $n(u)\ne0$ 的方向上成立，则差型与 $u$ 的一切配对都为零，故由 (5)
$$
                         \frac{e_X T_R^X}{e_Y T_R^Y}\to1 .
$$
(6) 尚未证明这种接触存在，也未证明其径向常数必相等。

[convex]: ../../20261211-ising-c4-09/tube.md
[strict]: ../../20261211-ising-c4-09/coefficient/tangent.md
[triangle]: ../../20261211-ising-c4-09/deform/distance.md
[read]: ../../20261211-tangent-uniqueness/thermal/read.md
[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[wedge]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
