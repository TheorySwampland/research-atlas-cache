# 一块经典面记录对远量子区域的严格一次以上衰减

采用题定三维无限格的零面自旋律 $\pi$，在格站完整矩阵上取[平面平方根纯态](../../20261211-ising-c4-07-radial-comparison/cone/plane.md)。允许先在任意有限组平面站读出任意给定的自旋值，以下一切量均在此后的归一态中计算。令 $E,F$ 是剩余零面上的两个有限站集，$E$ 装在半径 $a\ge1$ 的圆内，$F$ 距这个圆心至少 $d\ge K a$。$Z_E$ 是在自旋基读出 $E$ 的全部经典记录，$F$ 一侧保留完整量子系统。

**结论。** 设 $1/2<\alpha<1$ 取下述原格赔率上盖的指数。对足够大的固定 $K$，有
$$
   \boxed{\qquad
       I(Z_E:F)\le C (a/d)^{2\alpha}
                              (1+\log(d/a))^4 .
   \qquad}                                                         \tag{1}
$$
特别可将右端换成 $C_\gamma(a/d)^\gamma$，任取 $1<\gamma<2\alpha$。上盖与先读站数、图样和 $F$ 的大小无关。可在 $F$ 上作有限穷尽。此处损失的是一侧读成经典后的互信息。未把 (1) 当成任意量子条件下的 $I(E:F\mid B)$ 上盖。

## 用到的原格条件

采用[任意实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)与[严格滑动幂下的条件记录比较](../../20261213-bridge-entropy/work/fielddisk.md#2纯背景中一个大面的总变差)中的零场版本。在任意共同预钉扎下，一份半径 $r$ 的自旋记录与距中心 $s$ 以外全部自旋记录的联合密度相对边际乘积满足
$$
          |\log(\text{密度比})|\le C(r/s)^\alpha
                                     \quad(s\ge K_0r,\ r\ge1).
                                                                    \tag{2}
$$
在固定正比例间隔时可用常数，分成固定数目小片后按链式相乘。以上均用实际三维记录，允许体内、面上或两个分离的集合。所引候选输入按其自身状态采用。

先在关于零面对称的自由盒工作。每一估计只需给定尺度与固定缓冲能放进盒中，外盒可任意大。需要 (2) 的地方可以直接在有限盒用相同的实场赔率比较，去共同实场与补边后由临界接线比较上盖。固定有限目标处给定一批平面自旋后仍可按[任意钉扎的平方根论证](../../20261214-fixed-point-subtraction/work/pin.md)取自由耗尽。全程不取连续场极限。

## 中间记录固定后的低熵

若一个平面内区 $U$ 在半径 $r$ 中，外区是 $F$，其余全部平面站的值固定，$K_0r\le d$，可放大 $K_0$。以 $u,v$ 记 $U,F$ 两端的自旋。令
$$
         W(u,v)=\sqrt{\pi(u,v\mid\text{其它面自旋})},
                       \qquad \tau=W^*W .
$$
这里用计数测度，$W$ 的 Hilbert–Schmidt 范数为一。由 (2)，$W$ 与两边际平方根的外积在此范数下相距 $O((r/d)^\alpha)$。记 $\lambda_0$ 为 $\tau$ 的最大本征值，由一秩逼近得
$$
             p=1-\lambda_0\le C(r/d)^{2\alpha}.
$$
还有不依赖两端维数的 $\operatorname{tr}\sqrt\tau\le C$。具体地，在上半格取一层半壳 $H$，把 $U$ 与 $F$ 分开，半径在 $2r$ 与 $4r$ 之间，厚度取足以分隔最近邻步的固定格数，底边缺口已由中间平面钉扎填满。$r$ 有界时可用固定稍大倍数。$W$ 正比于上半空间配分数乘面内边权的平方根。按上半壳自旋 $h$ 把此配分数分开，得
$$
       W=\sum_h W_h,\qquad
       W_h(u,v)=W(u,v)\Pr(H=h\mid u,v,\text{其它面自旋}).
$$
每一 $W_h$ 秩至多一，因上半格分隔，面内的权重也已分开。条件概率逐点至多 $C\Pr(H=h\mid\text{其它面自旋})$，由 (2) 的固定间隔版，壳可分成固定数目小片。故每一项的迹范数等于其 Hilbert–Schmidt 范数，求和有共同上盖。这个论证只需要[两壳分解](../../20261211-ising-kac-fold/modular/split.md)所用的一个半壳。

令 $S$ 为冯诺依曼熵。把 $\lambda_0$ 以外的谱除以 $p$，其熵用半阶 Rényi 熵上盖，至多 $2\log(C/\sqrt p)$。于是
$$
             S(\tau)\le C(r/d)^{2\alpha}(1+\log(d/r)).
                                                                    \tag{3}
$$
$p=0$ 时直接取零。这一步避免以格站总数乘小误差。

## 混合权扰动的二次代价

在所有所用矩阵的支持上记
$$
  \|H\|_\rho^2 =
    \operatorname{tr} H\,D\log(\rho)[H]
     =\sum_{i,j}|H_{ij}|^2
        \frac{\log\lambda_i-\log\lambda_j}{\lambda_i-\lambda_j},
$$
重根读 $1/\lambda_i$，$\rho$ 为态，$H$ 自伴、无迹。此二次型是 $D(\rho+tH\Vert\rho)$ 在零的二阶导数，由相对熵联合凸性，其对 $(\rho,H)$ 一起凸。$D$ 在有两份态作输入时表量子相对熵，在 $D\log$ 中表矩阵微分。

若 $-\delta\rho\le H\le\delta\rho$，则
$$
               \|H\|_\rho^2\le C\delta^2\min(1,S(\rho)).           \tag{4}
$$
写 $H=\sqrt\rho\, T\sqrt\rho$，$\|T\|\le\delta$。由 $\lambda_i\lambda_j$ 乘上述差商至多 $\max(\lambda_i,\lambda_j)$，行列二次和给 $2\delta^2$。若最大根 $\lambda_0\ge1/2$，两标号都不等于零的部分至多 $2\delta^2p$。$H_{00}$ 由无迹性绝对值至多 $\delta p$。仅一标号为零的项用
$$
     \lambda_0\lambda_j
        \frac{\log\lambda_0-\log\lambda_j}{\lambda_0-\lambda_j}
         \le C\lambda_j(1+|\log\lambda_j|)
$$
求和，得 (4)。若最大根小于一半，熵至少 $\log2$。还用到
$$
       D(\rho+H\Vert\rho)\le\|H\|_\rho^2\qquad(\rho+H\ge0).
                                                                    \tag{5}
$$
沿仿射线段积分二阶导。因 $\rho+tH\ge(1-t)\rho$，对数微分的预解式积分给 $\|H\|_{\rho+tH}^2\le(1-t)^{-1}\|H\|_\rho^2$。具体在向量化矩阵上比较两份正预解式的张量积，再缩放积分变量。Taylor 积分余项的权 $1-t$ 消去该因子。

## 从外记录向内显露

令 $\eta$ 表 $F$ 以外全部尚未钉扎的面自旋，**包括** $E$。记
$$
      P_\eta=|\sqrt{\pi(\cdot\mid\eta)}\rangle
                            \langle\sqrt{\pi(\cdot\mid\eta)}|,
         \qquad \rho=E P_\eta,\qquad \rho_e=E[P_\eta\mid Z_E=e].
$$
这是 $F$ 的量子边际及其有记录版本。$P_\eta$ 的表示来自沿 $F$ 补集的自旋基取偏迹。

以 $r_0=K_1 a$ 起，$r_j=2^jr_0$，末档 $r_m\in[d/(2K_0),d/K_0]$，$K_1,K$ 取足够大。令 $\mathcal H_j$ 表 $\eta$ 在半径 $r_j$ 外的记录，随 $j$ 递减，另加平凡末项 $\mathcal H_{m+1}$。写
$$
  l_j=\frac{\Pr(Z_E=e\mid\mathcal H_j)}{\Pr(Z_E=e)},\qquad
          \sigma_e=E[l_0 P_\eta] .
$$
$l_{m+1}=1$，(2) 给 $|l_j-1|\le C(a/r_j)^\alpha$，且 $\rho/2\le\sigma_e\le 2\rho$。

在每个给定 $\mathcal H_{j+1}$ 的纤维上置
$$
    H=E[(l_j-l_{j+1})P_\eta\mid\mathcal H_{j+1}],\qquad
    \tau=E[P_\eta\mid\mathcal H_{j+1}].
$$
$H$ 无迹，且 $-C(a/r_j)^\alpha\tau\le H\le C(a/r_j)^\alpha\tau$。对 $j<m$，$\tau$ 正是 (3) 在 $r=r_{j+1}$ 时的条件态。故由 (4) 与联合凸性，
$$
   \|E[(l_j-l_{j+1})P_\eta]\|_\rho
       \le C (a/r_j)^\alpha(r_{j+1}/d)^\alpha
                         \sqrt{1+\log(d/r_{j+1})}.
$$
最后一档只用 (4) 的常数界即可。左边在各档先用同一个 $\rho$，可用三角不等式求和。于是由 (5)，
$$
        D(\sigma_e\Vert\rho)
              \le C(a/d)^{2\alpha}(1+\log(d/a))^3 .              \tag{6}
$$

尚有最里面一档。在每个 $\mathcal H_0$ 纤维中，$E$ 与 $F$ 的互信息至多 $F$ 的熵，因为 $E$ 已成为经典记录。先按 $Z_E=e$ 后的外记录分布作混合，再对 $e$ 取平均。由联合凸性和 (3)，
$$
  \begin{aligned}
  \sum_e \Pr(Z_E=e)D(\rho_e\Vert\sigma_e)
     &\le I(Z_E:F\mid\mathcal H_0)\\
     &\le C(a/d)^{2\alpha}(1+\log(d/a)).
  \end{aligned}                                                     \tag{7}
$$
这里 $\mathcal H_0$ 只在右侧作为经典记录读出。不能简单地给目标互信息加上这份记录，因它在较小倍率上可能已经很有信息。

## 改回真实的比较态

给任意 $\rho/2\le\sigma\le2\rho$ 和 $\omega$，三者同处于 $\rho$ 的支持内，写 $b=D(\sigma\Vert\rho)$。有
$$
          D(\omega\Vert\rho)
             \le 2D(\omega\Vert\sigma)+C b\log(e/b).              \tag{8}
$$
$b=0$ 时按零读。证明置 $H=\log\sigma-\log\rho$，$\|H\|\le\log2$。由相对熵变分式和 Golden–Thompson，
$$
 \begin{aligned}
 D(\omega\Vert\rho)-2D(\omega\Vert\sigma)
    &\le\log\operatorname{tr}\exp(\log\sigma+H)\\
    &\le\log\operatorname{tr}\sigma e^H
       \le b+C\operatorname{tr}\sigma H^2 .
 \end{aligned}
$$
取两态正谱 $s_i,r_j$ 和各自正交本征基 $u_i,v_j$，在概率 $s_i|\langle u_i,v_j\rangle|^2$ 下记 $T=\log(s_i/r_j)$。则
$$
      ET=b,\quad ET^2=\operatorname{tr}\sigma H^2,\quad
      E e^{-T}=1,\quad E e^T=\operatorname{tr}\sigma^2\rho^{-1}\le2.
$$
最后一式由 $\rho^{-1}\le2\sigma^{-1}$。在 $T\le L$ 上 $T^2\le C(1+L)(T+e^{-T}-1)$，在 $T>L\ge1$ 上 $T^2\le C e^T e^{-L/2}$。取 $L=2\log(e/b)$ 得 (8)。

将 (8) 用于 $\omega=\rho_e,\sigma=\sigma_e$，按 $e$ 加权，代入 (6)、(7)，即得 (1)。全程只为经典标签的最内一档动用特定条件态的熵，没有用量子相对熵的三角不等式。

## 薄切口的应用

在给定前序平面钉扎后，取[先读切口稿 (2)](../../20261214-fixed-point-subtraction/work/pin.md)的纯态分割 $E,A,B,C$。记录为 $Z_E$，则
$$
   0\le I(EA:B)-I(A:B\mid Z_E)
     =I(Z_E:B)+I(Z_E:BC)-I(Z_E:C)\le 2I(Z_E:BC).
$$
这里保留了经典测量这一步。因此可以逐站读取任意确定的面站集，每一次都在新钉扎的纯平方根态上使用 (1)。若第 $j$ 站距离这一步未钉住的 $BC$ 为 $d_j$，损失总和至多 $C_\gamma\sum_j(1+d_j)^{-\gamma}$。距离小时直接用单站维数。特别一条长切口上若各站到未测外界的距离至少为到最近端点的距离加一的 $\theta$ 次幂乘固定正数，$1/(2\alpha)<\theta<1$，则远离两端 $m$ 格的损失是 $O(m^{1-\theta\gamma})$，其中 $\theta\gamma>1$。这个上盖不依赖切口总长。
