# 二次速率的第一非真空谱点与磁窗重叠

采用[统一严格隙](strict.md)及[径向时钟](clock.md)。不假定二次速率的预解式紧。写 $B=A^\circ$，对应 $1+|y|^2$ 的最大加权型，$P_t=e^{-tA}$ 是未经变速的真面物理传递。$h_s$ 是以原点为中心、尺度为 $s$ 的正磁体窗预测，沿用严格隙稿。写 $\lambda_X=\inf\operatorname{spec}(B|_{1^\perp})$。

**结论。** 对固定形状的参考窗有与实际切线无关的常数 $c,C,\epsilon>0$ 使

$$
     \boxed{\qquad
       1+\epsilon\le\lambda_X\le C,\qquad
                 \|\mathbf1_{\{\lambda_X\}}(B) h_1\|\ge c .
           \qquad}                                                \tag{1}
$$

特别该投影非零，给出翻号奇的本征函数。它可由递增类向量作二次逼近，有非负梯度。没有在这里主张本征空间一维或与下一段谱隔开。

## 一份不必有全平面加权能量的测试

固定一条切线，取严格隙稿的递增类，沿该文规定的实现序列使用。若 $v$ 在此类并且 $v\in\operatorname{Dom}B$，则对同类的 $w$ 和任意固定 $t>0$ 有

$$
       \int(1+|y|^2)\,Dv\,D P_t w\,d\mu
                                   \le \langle Bv,P_t w\rangle .  \tag{2}
$$

两梯度非负，右边普通二次配对有意义。为证，先说明 $P_t w$ 有一列递增类的紧片预测逼近。取格上递增逼近，条件到半宽 $K R$ 的格面方片，所得仍递增。因为条件分布对指定自旋逐位随机递增，先在有限自由盒用单调更新，再传无限格。按[片迹强收敛 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)，条件均值趋于 $w_K=E[w\mid X_{B_K}]$，一般 $w$ 用有界连续面柱在二次中逼近，条件平均压缩即可。于是 $w_K$ 仍为递增类。$P_t w_K$ 在 $B$ 的型域，因[平方标定 (8)](../../20261211-ising-c4-05/energy/square.md)的 $O_{t,K}((1+|y|)^{-6})$ 能量均值远尾；对片迹读数可同界柱逼近，用固定正时间的梯度二次收敛和 Fatou。由定义，
$\int(1+|y|^2) Dv\,D P_t w_K\,d\mu=\langle Bv,P_t w_K\rangle$。
当 $K\to\infty$，$P_t w_K\to P_t w$ 于无权型域，左边用一条几乎处处收敛子列和 Fatou 即证 (2)。没有用 $P_t$ 保持 $B$ 型域。

## 递增近本征列

(1) 的上界用 $h_1$ 的二次范数正下盖和[平方标定 (1)、(8)](../../20261211-ising-c4-05/energy/square.md)的二次位置矩上盖。严格下界用严格隙稿。记 $\lambda=\lambda_X$。取均值零的递增类向量 $v_n\in\operatorname{Dom}B$，使

$$
      \|v_n\|=1,\qquad \|(B-\lambda)v_n\|=\delta_n\to0 .
$$

确实先取递增类的中心化读数触及 $[\lambda,\lambda+1/n)$，再作足够长的 $B$ 热演化和归一。递增类的线性张成稠密，热演化后归一谱的二次中心矩可以压到 $O(n^{-2})$。本页常数统一，以下各个 $n$ 的上确界可随 $n$ 增大。

置 $w_n=(v_n)_+$，必要时先把 $v_n$ 换成 $-v_n(-\xi)$，以保证 $\|w_n\|^2\ge1/2$。于是 $0\le Dw_n\le Dv_n$。置 $f_n(t)=\langle w_n,P_t w_n\rangle$。$w_n$ 的物理能量有共同上盖，故由谱 Jensen，$f_n(t)\ge \tfrac12 e^{-C' t}$。对 $1\le s\ll t$ 有

$$
      0\le -f'_n(t)
        \le C\frac{(s/t)^{p_*}}s f_n(t)
                 +s^{-2}[\lambda f_n(t)+\delta_n].                 \tag{3}
$$

内片同[严格隙 (5)](strict.md)，用严格壁臂 $p_*>1$ 及非负乘积分部。外部用 (2)，

$$
 \begin{aligned}
     \int_{|y|>s} Dw_n\,D P_t w_n\,d\mu
       &\le s^{-2}\langle Bv_n,P_t w_n\rangle\\
       &\le s^{-2}(\lambda f_n(t)+\delta_n).
 \end{aligned}
$$

末行用 $v_n\le w_n$ 和 $P_t w_n\ge0$。取 $s=t^{3/4}$，在固定充分大的 $t_0$ 以后，(3) 中 $f_n(t)$ 的系数有统一有限的全尾积分，且误差积分至多 $C\delta_n$。积分因子法给

$$
          (E w_n)^2=\lim_{t\to\infty}f_n(t)
                              \ge c_0-C\delta_n,\qquad c_0>0 .     \tag{4}
$$

这里用 $P_t$ 的常数核，$c_0$ 包含固定 $t_0$ 的 Jensen 下盖。该估计排除了第一谱段的递增列只由很稀的配置负担二次范数。

## 从一次下盖到固定磁窗

对全部充分大的 $n$，有 $E|v_n|\ge c_1>0$。将其截在固定 $[-k,k]$ 后中心化成 $z_n$，取 $k$ 足够大，则 $\|z_n\|^2\ge c_2>0$，因 $\|v_n-z_n\|_1\le2/k$ 且 $\|z_n\|_2\ge\|z_n\|_1$。又 $0\le Dz_n\le Dv_n$。有共同的物理长时上盖

$$
             \langle z_n,P_T z_n\rangle\longrightarrow0
                    \quad(T\to\infty)\quad\text{一致于 }n,X .
$$

具体按位置权的 Fourier 表示，$\widehat{Dz_n}=\Phi_n$ 的 $H^1$ 范数统一有界。由 $A\ge|\mathbf P|$，$z_n$ 的能量小于 $\delta$ 的谱质量至多
$\int_{|p|<\delta}\|\Phi_n(p)\|^2|p|^{-1}d^2p\le C\delta^{1/2}$。
末步对标量 $\|\Phi_n\|$ 用二维 $H^1$ 到 $L^8$ 及 Hölder，其弱梯度由向量梯度范数上盖。余下费用至多 $e^{-\delta T}$。

再在 $\|z_n\|^2=\int_0^\infty\langle Dz_n,D P_t z_n\rangle dt$ 中删去足够小的起段、足够长以后的尾段、以及剩下时间内足够大半径以外的位置。代价分别按物理能量、上段、二次位置尾及 Cauchy 支付，可统一压至 $c_2/2$。剩下紧集上有 $|D P_t z_n|\le C_k D h_1$，用严格隙稿 (2) 后的固定几何界，参考点移动固定距离用清洁 Harnack。故

$$
                 \langle v_n,A h_1\rangle
                     =\int Dv_n\,D h_1\,d\mu\ge c_3>0 .
$$

而 $D P_t h_1\ge c_4 D h_1$ 在全部位置、$0\le t\le 1/10$ 一致。用单梯度的近根比值，将外磁窗平移小距离前后按固定步数的清洁内点 Harnack 比较即可，内根总能先放到足够小的高度。因 $\langle v_n,P_{1/10} h_1\rangle\ge0$ 由梯度正性积分至无穷，得到

$$
                   \langle v_n,h_1\rangle\ge c_5>0 .
$$

在当前切线上取 $v_n$ 的二次弱子列极限。其范数至多一，与 $h_1$ 配对至少 $c_5$，且属于 $B$ 的 $\lambda$ 本征空间。故 (1) 成立。$h_1$ 的谱投影由 $e^{t\lambda}e^{-tB}h_1$ 强极限得到，$h_1$ 可用递增类面读数逼近，因为零层条件预测对非负窗递增，清洁壳给共同上界。故谱投影在递增类的二次闭包。先作用固定正时间的 $P_s$，再送 $s\downarrow0$，即知其梯度非负。

## 一致的固定窗恢复

由 (1) 对每个 $t>0$ 有

$$
         c^2 e^{-t\lambda_X}
             \le \langle h_1,e^{-t B} h_1\rangle
             \le C^2 e^{-t\lambda_X}.
$$

因此负对数除以 $t$ 在全部实际切线上以 $O(1/t)$ 的误差恢复 $\lambda_X$。使用[时钟 (1)–(4)](clock.md)，先取大而固定的 $t$，再按固定外半径截速并取原格极限，最后送 $t$ 到无穷即可。若直接在原格中使用 $h_1$ 的格预测，它与固定紧片面柱逼近的误差可由强收敛及二次压缩控制。式 (1) 没有说明 $h_1$ 本身就是第一本征向量。
