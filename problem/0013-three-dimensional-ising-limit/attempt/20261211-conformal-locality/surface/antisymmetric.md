# 比三次更小的磁行列式

在[半环带正锥](positive.md)的奇奇空间中取 $J=-1$ 子空间。存在固定 $\epsilon>0$，使得
$$
                 \|T_{ij}|_{J=-1}\|_{2\to2}
                        \le C(r_i/r_j)^{3+\epsilon}.                 \tag{1}
$$
关键是[三次上盖](third.md)只给上界，未预设三次方向存在或有准乘下界。以下用一对互为 $J$ 变换的正消息消去共同部分，无需选定正方向的归一化。

## 固定长度收缩

设 $S_{ij}=(r_j/r_i)^3T_{ij}$。所有乘积 $\|S_{ij}\|\le C$，$S_{ii}=1$，取 $C\ge2$。单步由图样密度有二次到上确界的上盖，伴随亦然。由[严格正配对 (1)](positive.md)先各平滑一步得到，给定 $K,\delta>0$，有固定长度 $m\ge6$ 和 $c_{K,\delta}>0$，当 $j=i+m$，
$$
 \begin{gathered}
  x\in\mathscr C_i^+,\quad y\in\mathscr C_j^-,\quad
  \|x\|\le K,\ \|y\|\le1,\qquad
  \|S_{i,i+2}x\|,\ \|S_{j-2,j}^*y\|\ge\delta\\
               \Longrightarrow\quad \langle S_{ij}x,y\rangle
                                              \ge c_{K,\delta}.
                                                                    \tag{2}
 \end{gathered}
$$
以下范数为二次范数。$i$ 只需充分大，取决于最后选定的有限个参数。

先处理 $u_0\in\mathscr C_i^+$、$v_0=Ju_0$、$\|u_0\|,\|v_0\|\le B$，其中 $B\ge1$ 固定。将证明给定任意 $0<\eta<1$，传过固定长段后 $S(u_0-v_0)$ 的范数至多 $\eta$。在每轮的当前位置 $a$，记 $u,v=Ju$ 为当前正向量对，假设 $\|u\|,\|v\|\le K=10C(B+1)$。若 $\|S_{a,a+2}u\|<\delta$，则两者之差在传过这两步及任意余段后至多 $2C\delta$。

否则取 $b=a+m$，尝试把 $u,v$ 各减去同一份平均量。写 $S=S_{ab}$，
$$
           u'=S u-\tfrac\lambda2 S(u+v),\qquad v'=Ju',
$$
其中 $0<\lambda\le1/2$ 足够小，只依 $K,\delta$。对任意单位 $y\in\mathscr C_b^-$，若反传两步的范数至少 $\delta$，则由 (2) 取 $\lambda C K\le c_{K,\delta}$ 后有 $\langle u',y\rangle\ge0$。若不足 $\delta$，则由对偶性和分段乘积界有 $\langle u',y\rangle\ge-\lambda C K\delta$。故 $u'$ 到 $\mathscr C_b^+$ 的距离至多 $\lambda C K\delta$，这是闭凸锥的距离对偶公式。取最近点为下一轮的 $u$，其 $J$ 像为下一轮的 $v$。

## 累计误差

写 $a_k=i+km$，$s_k=u_k+v_k$，$w_k=u_k-v_k$。若未提前结束，逐轮有
$$
 \begin{aligned}
        s_{k+1}&=(1-\lambda)S_{a_k,a_{k+1}}s_k+e_k,\\
        w_{k+1}&=S_{a_k,a_{k+1}}w_k+\widetilde e_k,\qquad
        \|e_k\|,\|\widetilde e_k\|\le2\lambda C K\delta .
 \end{aligned}
$$
所以
$$
 \begin{aligned}
     \|s_k\|&\le 2CB(1-\lambda)^k+2 C^2 K\delta,\\
     \|w_k-S_{i,a_k}w_0\|&\le2k\lambda C^2 K\delta .                \tag{3}
 \end{aligned}
$$
设 $k_0=\lceil L/\lambda\rceil$，先选 $L$ 后选 $\delta$，最后才确定 $m,\lambda$。因此 $k_0\lambda\le L+1$。让 $2(L+1)C^2 K\delta\le1$，两份向量各自的范数均由 $K$ 上盖，逐步归纳合法。提前结束时，由 (3) 和两步小量界，额外再传至任意指定终点都至多 $2C\delta+2(L+1)C^2K\delta$，对以前误差可直接传到终点。

锥并不要求关于当前二次范数自对偶。为从小的和推出小的差，终点另加一步。对任意对面二次单位向量，其反传一步的 $S^*$ 值可由两份负向锥向量之差逼近，误差至多 $\zeta$，两向量范数至多 $B_\zeta$，由[一步正锥逼近](positive.md)。故
$$
        \|S_{a_k,a_k+1}w_k\|
                         \le 2 B_\zeta\|s_k\|+2K\zeta .
$$
这是因为每个负向锥向量与 $u_k,v_k$ 的两个配对都非负。取 $2K\zeta\le\eta/4$，再选 $L$ 使 $4B_\zeta CB e^{-L}\le\eta/4$，随后令 $\delta$ 足够小支付 (3) 及提前结束的全部费用。由此得到预定的 $\eta$ 界，而不要求 $\lambda$ 相对 $\delta$ 有任何幂下界。

## 任意反对称输入

对单位 $x$ 且 $Jx=-x$，用[一步逼近](positive.md)将 $S_{i,i+1}x$ 在误差 $1/(4C)$ 内写成两份正向锥向量 $p-q$，二者范数有固定上盖。施加正交投影 $(1-J)/2$，所得近似恰为 $u_0-Ju_0$，$u_0=(p+Jq)/2$。在上节取 $\eta=1/4$，所以固定长度后 $S$ 在该子空间上的范数至多 $1/2$。逐段复合，有限个初始尺度及终端余段用三次上盖，得到 (1)。

## 两条奇腿

对半径 $r$ 内的奇函数 $F_1,F_2$ 和半径 $R$ 外的奇函数 $G_1,G_2$，有
$$
 \left|\det(E_H[F_iG_j])_{i,j=1,2}\right|
                  \le C(r/R)^{3+\epsilon}
                        \prod_i E_H|F_i|\prod_j E_H|G_j| .          \tag{4}
$$
因为 $(F_1(\sigma)F_2(\tau)-F_2(\sigma)F_1(\tau))/\sqrt2$ 在奇奇空间内且 $J=-1$，和对应外端的配对就是该行列式。在首尾各用固定倍传递把绝对一阶矩换成二次范数，再取中间的整段二幂网格，用 (1) 即可。这里 $r_i$ 的公比为 $D_0$。允许用更一般的条件投影代替内端，特别是先把一枚有完整小盒的自旋投影到其外侧，范数就多一个相应的磁化因子。
