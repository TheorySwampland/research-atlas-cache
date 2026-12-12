# 质量约化消去全部静止角并固定场律

Lacia，ising-max-02。固定题定模型，取[质量约化 (1)–(4)](order.md)的同一逆权及候选输入。另用 12 [降阶 (1)–(3)][ladder]、[有限静止角稠密 (1a)][dense]（Git blob d0bcd27dd0ea、bb8b5d8b90b8），06 [短长度 (1)][short]（78a1551cde6d），t16w [逆权 (1)–(3)][inverse]（0d6cfd524483）及本端[零静止角判据 (1)–(2)](../origin/threshold.md)（47c8f463）。保留判据稿的反向支撑、固定点选择等物理前提。以下不是对上游全链的再验收。

## 结论

假设 $B=\sup_j B_j<\infty$，且[带宽条件 (1)](order.md)成立。则
$$
 \boxed{\begin{aligned}
       & S z_r=0\qquad(r>0),\\
       & z_{r,X}=B\,a_X\,r^{2\delta} J_X[b_{\delta+1}(rm)]
                         \qquad(r>0,\ \tau\text{ 几乎处处}),\\
       & X\text{ 的全律以 }d=1/2+\delta\text{ 伸缩协变}
                                  \qquad(\tau\text{ 几乎处处}).
 \end{aligned}}                                                      \tag{1}
$$
$a_X$ 是严格正的常数，对同一条切线不随 $r$ 改变。$J_X$ 为该条切线的单磁嵌入，内积第二槽线性。此处 $S$ 为静止角，$\mathcal J=MS$。前一稿的 $I=\mathscr E\mathcal B^{-1}$ 从参考质量二次空间等距进入实际逆权内部空间。本页的重点是从 $I$ 的质量交织回到原来的单磁列。

## 先在参考空间作投影

记 $P_k=\mathbf1_{|S|=k}$，$k\ge0$。这里不用 $P_k$ 表光荷。设 $w\in L_r=\mathbf1_{\Lambda\le r}\mathcal K$，且 $|S|\le j$。则
$$
     \boxed{\quad
       \mathscr E^*P_k w\ \text{支在 }[0,r],\qquad
       \langle z_r,P_k w\rangle=0\quad(1\le k\le j).
     \quad}                                                         \tag{2}
$$
第一句也对 $k=0$ 成立。长度支撑只在 $\mathscr E^*$ **之后**断言。

取实偶 Schwartz 磨光窗 $\chi(\epsilon M)$，$\chi(0)=1$，余弦原像支在 $[-\epsilon,\epsilon]$。写 $w'=\chi(\epsilon M)w$，则长度至多 $r+\epsilon$ 且有全部质量和 $\mathcal J$ 图。按 12 降阶稿中两种生成元保持支撑的证明，依次作用得
$$
        M^{2j}P_k w'=
            \left[\prod_{0\le l\le j,\ l\ne k}
                      \frac{\mathcal J^2-l^2 M^2}{k^2-l^2}\right] w'
                             \ \in L_{r+\epsilon} .
                                                                    \tag{3}
$$
$k>j$ 时直接为零。有限阶下质量和静止角的联合谱演算合法。由于 $I$ 交织质量且 $\mathscr E$ 的像约化长度，
$$
      m^{2j} I^*P_k w'
                  =\mathcal B(\mathscr E^* M^{2j}P_k w')
$$
是 $m$ 的偶整函数，指数型至多 $r+\epsilon$，有多项式乘 $e^{(r+\epsilon)|\Im m|}$ 的上盖，直接用核 $b_\delta$ 及紧支 Cauchy 估计。除以 $m^{2j}$ 的可能极点由 $I^*P_k w'\in L^2(d\nu_*)$ 排除，因实轴上任何正阶极点都不平方可积。除后仍有同样的型。由普通 Fourier 支撑定理，或对离开 $[-r-\epsilon,r+\epsilon]$ 的紧支测试沿虚方向移线，其 Fourier 支在该段。按带宽稿 (4) 前的 Beta 积分论证，这个偶函数作 $\mathcal B^{-1}$ 后支在 $[0,r+\epsilon]$。两种变量的权都正比 $m^{2\delta-1}$，反向用同一公式即可。故 $\mathscr E^*P_k w'\in L^2([0,r+\epsilon],d\mu)$。送 $\epsilon$ 至零即得 (2) 的第一句。

现在 $g=I^*P_k w$ 自身是 $\mathcal B$ 的紧支输入的输出，因而连续到零，且
$$
             g(0)=\langle z_r,P_k w\rangle .
$$
当 $k\ge1$ 时，用[质量交织 (2)](order.md)、06 短长度 (1) 的全输出误差及 t16w 逆权 (2) 有
$$
 \begin{aligned}
   \|\mathbf1_{m\le u}g\|
      &\le\|\mathbf1_{M\le u}P_k w\|\\
      &\le C_{r,j} u^{\eta}\sup_X h_X(u)\,\|w\|
       \le C'_{r,j} u^{\delta+\eta/2}\|w\|
                                 \qquad(0<u\ll1).
 \end{aligned}
$$
这里 $h_X(u)=g_X(1/u)/\sqrt u$，主项被 $P_k$ 消去，最后取逆权稿的误差小于 $\eta/2$。但 $\nu_*((0,u])$ 为正常数乘 $u^{2\delta}$，故 $g(0)=0$。这是每个固定 $j$ 的极限，不用关于 $j$ 的一致估计。

在 (2) 中对 $k=1,\dots,j$ 求和，得到
$\langle z_r,(1-P_0)w\rangle=0$。按 12 稠密性，在固定 $L_r$ 内取所有 $j$ 的并逼近 $z_r$ 本身。于是
$\|(1-P_0)z_r\|^2=0$。此证法只在最终一步令自旋上限趋无穷。

## 识别原磁点

在各正有理 $t$ 上，$z_{t,X}$ 为实际长度带的相容代表，几乎每个 $X$ 上同时成立。确实 $z_{t,j,X}$ 对 $j$ 是嵌套投影，范数平方的极限可积，故逐点强极限存在且仍代表所有有限层的系数。它现已在静止零行。令
$$
     a_t(X)=\frac{\|z_{t,X}\|^2}{B t^{2\delta}},\quad
     q_X(t)=\frac{z_{t,X}}{B t^{2\delta}},\quad
            \Phi_X=J_X1 .
$$
有 $\|z_{t,X}\|h_X(1/t)\gtrsim1$。用 $J_X\chi(t m)$ 的短长度单磁测试即可，其系数为一，范数由质量累计及快降控制。于是按 06 短长度 (1) 用固定自旋上限二，在 $0<u\le1/t$ 上
$$
   \boxed{\quad
     \|\mathbf1_{M\le u}\big(q_X(t)-a_t(X)\Phi_X\big)\|
        \le C(tu)^\eta h_X(u) a_t(X).
   \quad}                                                           \tag{4}
$$
这里确实 $\mathfrak c_X(z_{t,X})=\|z_{t,X}\|^2$。将 06 原估计除以 $B t^{2\delta}$ 时用到的比值为
$1/(h_X(1/t)\|z_{t,X}\|)$，有共同上盖。

由参考表示，见[带宽稿 (3)](order.md)，$\mathbf1_{M\le u}q(t)$ 在固定紧质量带强趋向 $I\mathbf1_{m\le u}$。还可直接逐切线读取。对整数 $u>0$，记 $w_u=(I\mathbf1_{m\le u})$。由质量交织，对全部有理 $t>0$ 有
$$
      \mathbf1_{M\le u} q_X(t)=b_{\delta+1}(tM)w_{u,X}
                                      \qquad\text{几乎处处}.
$$
可数取交，故固定 $u$ 后在每条合格切线上都有普通范数极限 $w_{u,X}$。先取任一使 $\mathbf1_{M\le u}\Phi_X\ne0$ 的整数 $u$，由 (4) 知 $a_t(X)$ 沿有理 $t\downarrow0$ 有界，再取与此磁波的配对，知它有极限 $a_X$。放回所有整数带得 $w_{u,X}=a_X\mathbf1_{M\le u}\Phi_X$。所以
$$
            q_X(t)=a_X J_X[b_{\delta+1}(tm)]
                    \qquad(t>0\text{ 有理}).
$$
直接取其低质量系数，得 $a_t(X)=a_X$，由短长度测试知 $a_X>0$。原点判据稿 (1) 后的 Bessel 上盖给关于 $t>0$ 的范数连续代表。

## 接回物理判据

在同一条合格切线，任意 $R>r$ 和 $w\in L_r\cap\ker S\cap\operatorname{Dom}M^2$，可先取 $R$ 有理。$M^2w\in L_r\cap\ker S$，其系数为零，由质量余弦差商和低带定义即得。故
$$
           0=\langle z_{R,X},M^2w\rangle
              =B a_X \langle R^{2\delta}J_X[b_{\delta+1}(Rm)],M^2 w\rangle .
$$
由 $R$ 连续性给全部实数门槛。这正是[零静止角判据 (2)](../origin/threshold.md)的全部测试，给 (1) 末行。若此条件仅对指定紧不变集上的某份 $\tau$ 成立，只得到该测度几乎处处的结论。未把一份逆权的支撑与所有实际切线等同。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[dense]: ../../20261212-ising-12-scale-flow/finite.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[inverse]: ../../20261211-conformal-locality/disk/inverse.md
