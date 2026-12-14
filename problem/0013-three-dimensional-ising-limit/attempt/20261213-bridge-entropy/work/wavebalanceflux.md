# 有限读数分支的正能量恒等式和二点振幅极限

## 1　长度振幅能否回摆

采用[齐次读数](wavebalanceflow.md)的全部记号和候选输入，特别是 02 [两端 (1)–(3)][two]和[局部质量图 (3)–(4)][eigen]。固定一条题定实际切线，**只设** $K_2(X)<\infty$。由齐次稿，存在唯一 $P$，$\|P\|=K_2(X)$，在 $\mathscr W$ 上有
$$
                 H^2(P-QZ/4)=0 .
$$
记 $\delta$ 为长距积点的共同磁维数减 $1/2$。令 $S_T=e^{-q_T/2},\ f_T=S_T^2$，故 $N(T)=\|S_T Z\|^2$。以下为纸面候选。

**定理。** 对每个 $T>0$，$S_T P$ 在质量一阶图，且
$$
 \boxed{\quad
     \partial_{\log T}\log\frac{N(T)}{T^\delta}
         =\frac{\|M S_T P\|^2}{T N(T)}+D(T),\quad
     D(T)=-\frac{\Re\langle P,f_T(\delta-q_T)Z\rangle
                       +\|\sqrt{q_T}S_T P\|^2/(4T)}{T N(T)} .
       \quad}                                                      \tag{1}
$$
故 $D(T)=O_X(h_T/T)$ 于长距端，修正后
$$
    \frac{N(T)}{T^\delta}
         \exp\left(\int_T^\infty D(t)\frac{dt}t\right)
$$
非减。**真实磁点的热二点振幅 $T^\delta n(T)$ 必有有限极限**，且
$$
 \boxed{\quad
      \lim_{T\to\infty}T^\delta n(T)>0
       \quad\Longleftrightarrow\quad
          \int_1^\infty \frac{\|M S_TP\|^2}{T N(T)}
                                           \frac{dT}T<\infty .
       \quad}                                                      \tag{2}
$$
若二点振幅趋零，长度振幅必趋于无穷。无须假设整个长距尾部的角差有任何给定次数。有限读数条件的充分输入之一，是在任意稀疏的长距子列满足[长距稿 (3)](wavebalancetail.md)的上盖。

## 2　二阶调和只剩一个标量右端

写 $Y=P-QZ/4$。它是相容的局部普通向量，
$$
                   \|L_R Y\|\lesssim\|P\|+R^2/h(1/R).
$$
对 $v\in\mathscr W$，$B(v)=\langle Y,Hv\rangle$ 在余弦作用下不变。确实 $B(\cos(tM)v)$ 是偶函数，二阶导数等于零，在任一有限时间段可只用 $Y$ 的固定长度截断。取 $\chi(0)=1$ 的偶 Schwartz 质量窗，余弦时间支撑在 $[-1/2,1/2]$。若 $L_r v=v,\ c(v)=0$，则 $R>2r$ 时
$$
 \begin{aligned}
      |B(v)|&=|\langle Y,H\chi(RM)v\rangle|\\
             &\lesssim(\|P\|+R^2/h(1/R))R^{-2}
                      (r/R)^\eta\frac{h(1/R)}{h(1/r)}\|v\|
                         \longrightarrow0 .
 \end{aligned}
$$
使用 02 两端 (1) 于 $m^2\chi(m)$。故 $B$ 是 $c$ 的倍数。用齐次稿第 3 节同一热分片取 $v=U(a)$，由
$\langle Y,U(a)\rangle=\beta-\delta a$ 及 $c(U(a))=1$ 知倍数为 $\delta$。因此
$$
                        H Y=\delta Z .                            \tag{3}
$$

说明图正则性。再积分两次即得 $\cos(tM)Y=Y-t^2\delta Z/2$ 的局部普通向量式，用有限长度测试先在 $\mathscr W$ 上验证，再用小时间余弦平滑逼近。故在长度 $\le2R$ 的带内，$Y$ 等于 $\chi(RM)L_{3R}Y$ 加上固定常数乘 $R^2Z$。这里用余弦核积分，常数只含 $\chi$ 的核二阶矩及 $\delta$。乘 $\Lambda/R$ 的光滑截断，其在 $[0,1]$ 为一，在 $[2,\infty)$ 为零。第一项的质量图半范数受 $C R^{-1}\|L_{3R}Y\|$ 控制，由 $\|M\chi(RM)\|\lesssim1/R$ 及图乘子公式。第二项以及截断的 $QZ/4$ 的该半范数受 $C R/h(1/R)$ 控制，由 02 局部质量图 (3)。截断在零附近取常值即可。

由此 $P$ 属局部一阶图，截断图范数随 $R\to\infty$ 至多多项式增长。式 (3) 可对有限长度一阶图测试，先用小时间平滑在稍大长度带中逼近。固定任意负 Gaussian 权的全轴公式则可用二幂长度分带求和，图乘子估计控制截断导数。这一步未假定 $P$ 在全轴一阶图。

## 3　正能量与可积误差

令 $J=-HQZ/4$ 仅按局部型读。由 (3)，$J=\delta Z-HP$，故 02 局部质量图 (4) 给
$$
             H f_T Z=T^{-1} f_T\big((\delta-q_T)Z-HP\big).        \tag{4}
$$
与 $Z$ 配对时，左侧由局部调和为零，右侧 $q_T$ 的读数为 $N(T)d(T)$。因此
$$
           N(T)(d(T)-\delta)=-\Re\langle MP,M(f_T Z)\rangle .
$$
此处及下式包含未截断 $MP$ 的配对均指先取大长度局部代表，再撤截断。与 $P$ 配对 (4) 给
$$
      T N(T)(d(T)-\delta)=
          \Re\langle MP,M(f_T P)\rangle
                            -\Re\langle P,f_T(\delta-q_T)Z\rangle.
$$
最后用真实长度的乘子平方公式，
$$
       \Re\langle MP,M(f_T P)\rangle
               =\|M S_TP\|^2-\|\sqrt{q_T}S_TP\|^2/(4T).
$$
所有尾部的合法性都由上节给出。得 (1)。误差上盖用 $\|f_T(\delta-q_T)Z\|\lesssim1/h_T$ 和 $N(T)\asymp h_T^{-2}$。积分后修正振幅非减，修正因子为 $1+O_X(h_T/T)$。

由齐次稿的所有长距积点固定及 02 的角差连续性，$\epsilon(T)\to0$，同时 $n(2T)/n(T)\to2^{-\delta}$ 及 $N(T/2)/N(T)\to2^{-\delta}$。由
$$
 \left|\frac{N(T)\sqrt{n(2T)}}{\sqrt{N(T/2)}}-1\right|
     \le \frac{\|N(T)U(T)-f_TZ\|}{\sqrt{N(T/2)}}\lesssim\epsilon(T)
$$
得到 $N(T)n(T)\to1$。于是磁振幅趋向修正长度振幅极限的倒数，约定无穷的倒数为零。取对数再由 (1) 积分即得 (2)。

## 4　次主项在哪里

若 $P\in\operatorname{Dom}M$，则 $\|M S_TP\|\lesssim\|MP\|+T^{-1/2}\|P\|$，故 (2) 的积分有限且 $N(T)=C^{-1}T^\delta(1+O_X(h_T/T))$，其中 $C=\lim T^\delta n(T)>0$。这里未主张磁二点也有相同的余量。

若另有[长距稿 (3)](wavebalancetail.md)所说的**全尾**角差上盖，则直接比较该稿 (4) 和 (1) 得
$$
           \frac{\|M S_TP\|^2}{N(T)}=-\beta+O_X(h_T).
$$
所以 $\beta<0$ 需要普通补偿波 $P$ 在质量图中有发散的尾。更确切地，对于任意 $b_T=o(\sqrt{N(T)})$，
$$
         \frac{\|\mathbf1_{M>b_T} M S_TP\|^2}{N(T)}
                               \longrightarrow-\beta ,
$$
因被删去部分至多 $b_T^2\|P\|^2/N(T)$。在长距极限中，非零的该项完全来自逃向高质量的能量。

(1) 的方向须用 $K_2<\infty$ 给出的全局补偿波。若 $K_2=\infty$，有限带内最小范数代表随带宽发散，(1) 中的误差未必在大端可积。尚无不丢失该方向的统一截断，故没有排除非固定回归。

[two]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
