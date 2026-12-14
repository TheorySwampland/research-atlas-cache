# 一项严格齐次的伸缩读数和长距逃逸

## 1　允许读数无穷

用[长距有号项](wavebalancetail.md)的全部记号、物理条件与候选输入，另用 02 [共同磁测试][weak]、[截锥强预解 (1)][cone]、[两端 (2)–(3)][two]。二点轴距一归一，$X_R=\sigma_{\log R}X$ 表示将原距离 $R$ 作为一。令 $\mathscr W_X$ 为所有有限长度、在每阶 $H$ 算子域的波，定义
$$
       K_2(X)=\sup_{0\ne v\in\mathscr W_X}
                   \frac{|c(Q H^2 v)|}{4\|H^2 v\|}
                                  \qquad(0\le K_2\le\infty).
$$
在正质量内部空间 $\ker H=0$。以 $\mathcal F$ 记固定集。以下为纸面候选。

**定理。** 读数 $K_2$ 下半连续，零集恰为 $\mathcal F$，且
$$
 \boxed{\qquad K_2(X_R)=\frac{h_X(1/R)}{R^2} K_2(X).\qquad}         \tag{1}
$$
它与单条轨道远处的角由下式联系，
$$
 \boxed{\qquad K_2(X)\le \liminf_{T\to\infty}
                            T\sqrt{N(T)}\,\epsilon(T).\qquad}       \tag{2}
$$
每一条 $K_2(X)<\infty$ 的轨道在长距的**所有**积点均为固定场，且磁维数相同。因而上式右端仅须沿**一条任意稀疏子列**有界就足够。相反，只要正向极限集中有非固定场，则 $K_2(X)=\infty$，角差除以 $h_T/T$ 沿整个长距尾部趋于无穷。

更强地，对任意非空紧集 $C$，
$$
        \liminf_{T\to\infty}\inf_{X\in C}
           T\sqrt{N_X(T)}\,\epsilon_X(T)\ \ge\ \inf_C K_2 .       \tag{3}
$$

## 2　下半连续性与有限时间比较

零集由 02 [单波判据 (2)][eigen]给出。(1) 中 $H_R=R^2H$，$Q_R=R^{-2}Q$。磁常数点由 $n_R(t)=n(R^2t)/h_X(1/R)^2$ 变为 $\Phi/h_X(1/R)$，故对偶方向变为 $h_X(1/R)Z$，也可直接用低质量定标定义。对 $\mathscr W$ 的条件在同一变换下不变，得 (1)。

为给变动切线上的共同测试，取任一偶 Schwartz 窗 $\chi$，余弦时间支撑紧，取 $\gamma\in C_c^\infty([0,\infty))$。写
$$
                  S_X=\chi(M_X)\gamma(\Lambda_X).
$$
$S_X$ 的输出落在某个固定长度带 $\Lambda\le b$ 内，且在每阶质量域。固定 $\chi,\gamma$ 时，两个算子 $S_X,H_X^2 S_X$ 一致有界。取实窗，在内部空间有
$$
  c_X(Q_X H_X^2 S_X u)=
             \langle S_X^*H_X^2 q(\Lambda_X)Z_X,u\rangle ,
$$
$q(r)$ 为紧支连续窗，在 $[0,b]$ 等于 $r^2$。这里 $S_X^* H_X^2$ 取 $(H_X^2 S_X)^*$，无须 $q(\Lambda_X) Z_X$ 在 $H_X^2$ 的域中。

说明传递。按 02 共同磁测试，在外部变量上乘固定 $b_{\rm light}>0$ 紧支光滑单位包。平移联合谱连续有界函数保强收敛，故质量乘子保强收敛。截锥强预解的 (1) 给同一结论于内部长度的连续有界函数，故上述算子及伴随的有限乘积均可用。紧支窗 $q(\Lambda) Z$ 也强连续。确实先用 $q(\Lambda) U(B)/n(B)$ 代替，固定 $B$ 的热磁点波由时空磁测试截去质量两端再撤截断，误差由磁谱幂界控制。令 $B\to\infty$，两端 (2) 的对偶估计给固定长度窗上一致范数逼近，亦见 02 [零质量方向 (2)][angle]。由此 $S_X^*H_X^2 q(\Lambda_X)Z_X$ 也强连续。

若 $K_2(X)>L\ge0$，可选上面的窗和一枚强连续输入 $u_X$，使
$$
         |c_X(Q_XH_X^2S_Xu_X)|>4L\|H_X^2S_Xu_X\| .
$$
确实先取 $\mathscr W_X$ 中一枚严格见证。取 $\gamma$ 在其长度带为一，$\chi(\tau M)$ 取趋于恒等的紧时间偶平滑窗。因输出长度带共同有界，普通范数收敛和 $H^2$ 图收敛同时传递分子和分母。固定一个足够小的 $\tau$ 后，输入可以只用有限个强连续向量逼近。此处甚至只需用两算子 $H^2 S$ 和 $(H^2 S)^*$ 的有界乘积作用在 $q(\Lambda)Z$ 上生成的向量。理由是令 $D=H^2 S$，$z=q(\Lambda)Z$，则比值的四倍上确界为 $\|\operatorname{proj}_{\overline{\rm Ran}\,D}z\|$。用 $u=D^*(DD^*+\lambda)^{-1}z$，$\lambda\downarrow0$，即可逼近。固定正 $\lambda$ 的预解可一致多项式逼近。因此可以使见证、分子和分母均为强连续构造，不要求对不同内部空间任意延拓。此不等式在一个开邻域保持，得下半连续性。

[长距有号项 (1)](wavebalancetail.md) 的极限在上述各组测试上均匀成立。确实长度上端和 $\|H_X^2v_X\|,\|v_X\|$ 共同有界，余项只需 $O(T^{-1}+(Th_T)^{-1})$，对整族趋零。固定见证后可在邻域中保留分母正下盖及比值的严格余量。由该稿 (5) 和 Cauchy，得同一邻域中所有充分大时间都有 $T\sqrt{N(T)}\,\epsilon(T)>L$。对 $L<\inf_C K_2$ 用有限覆盖即得 (3) 和 (2)。

## 3　有限值分支的全部长距积点

若 $K_2(X)<\infty$，则 $R\to\infty$ 时 (1) 右侧趋零，下半连续性给任一积点在零集。以下恢复同一维数，无需全尾角差上盖。

由 Riesz 和 $H^2\mathscr W$ 稠密，存在唯一普通向量 $P$，$\|P\|=K_2(X)$，满足
$$
                 \langle P,H^2v\rangle=c(QH^2v)/4
                                      \qquad (v\in\mathscr W).
$$
把 $v$ 取为 $U(a)$，$a>0$。虽不在有限长度带，但可用热磁点的余弦时间分片逼近，质量窗乘 $m^4$ 只多固定次分部，片范数仍是 Gaussian 衰减乘多项式。长度带至多线性增长，故两槽同时收敛。于是
$$
   \frac{d^2}{da^2}\{a b_1(a)-\langle P,U(a)\rangle\}=0,
       \qquad b_1(a)=\langle Z,q_a U(a)\rangle.
$$
因此 $b_1(a)=\delta-\beta/a+O(K_2(X)h_a/a)$。其中 $\delta,\beta$ 为两实常数，记号同[前篇 (7)](wavebalancetail.md)。这在 $K_2<\infty$ 时已成立，无须预设 (2) 右侧有限。

$b_{1,X_R}(1)=b_{1,X}(R^2)$，固定档的 $b_1$ 连续。后者由第 2 节的固定长度截断及热磁点的共同 Gaussian 尾得到。固定场上 $b_1$ 等于磁维数减 $1/2$，由固定参考式。因此全部长距积点具有维数 $1/2+\delta$。

## 4　剩余阻碍

在任一与固定集不交的紧不变集上，(3) 右侧为无穷。每条向前复归的非固定切线也必取无穷。相反，有限正值的分支确有严格方向。选共同足够大的 $R_0$，(1) 在每步 $R_0$ 上至少减半。若此分支的轨道有反向固定积点，则 $K_2$ 在接近该固定点时沿反向轨道发散，而在该点取零，下半连续性容许此现象。这说明仍不能直接把截断 $K_2/(1+K_2)$ 当作在固定集连续的端点势，更不能从伸缩不变测度中直接去掉 $K_2=\infty$ 的分支。

[weak]: ../../20261211-ising-c4-02-entropy/infinite/weak.md
[cone]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
[two]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
[angle]: ../../20261211-ising-c4-02-entropy/glancing/angle.md
