# 低增长源在变动切线间的强紧性

Lacia，ising-max-02。模型、$\lambda_*$、两个增长空间与候选前件同[不截自旋计数](volume.md)。另参照[两端的传播证明](../glancing/liouville.md)和 03 [变动切线的强副本][transfer]。$\lambda_*=1/2$ 的版本不依赖严格提高的分支。

## 热传递在强副本外的上盖

对任意 $0<r<s$，在内部 Hilbert 超积里取强副本的正交补，不另要求输入的长度或质量紧性。以 $\mathcal T$ 表示计数稿的热传递，则
$$
 \boxed{\quad
     \big\|[\mathcal T_{r,s}]\vert_{\perp}\big\|\le (r/s)^{\lambda_*}.
 \quad}                                                             \tag{1}
$$
方括号是原网有界算子的超积，强副本及其正交补均约化这份作用。不要求原网在同一谱窗外逐个作定值谱分解。

先说明强传递，可令 $r_i\to r,\ s_i\to s$。右槽先用有限长度连续截断，误差在给定强列上一致小，因 $\mathcal T$ 收缩。对有限长度输入，加热再乘 $e^{r_i^2 Q_i/2}$，有一致的正 Gaussian 长尾余量，正如热传递稿 (3) 前。确实一枚离输入长度窗距离 $L$ 的外尾只需热时间 $(r_i^{-2}-s_i^{-2})/4$ 的余弦原像在 $|t|\ge L$ 的部分。该尾的平方指数系数严格大于 $r_i^2/2$，正内紧段上一致。截去长端后逐项为连续演算。伴随则在有限长度输入上先乘正权，再加热乘负权，故也保强列。只用了 $r<s$ 的情形。

取有界单位列 $z_i$ 在强副本外。证明 (1) 可先对每个 $i$ 在普通范数中将 $z_i$ 逼近到 $o(1)$ 的有限长度输入，不要求长度上端一致。令 $w_{i,t}=\mathcal T_{t,s}z_i$。固定 $\lambda<\lambda_*$。在 $r\le t\le s-\epsilon$，有
$$
    \sup_t \|\mathbf1_{\mathfrak h_{i,t}\le\lambda} w_{i,t}\|
                                             \longrightarrow_\omega 0 .
$$
若不然按近最大值取 $t_i$，用低谱单位球强预紧和刚才的伴随传递即矛盾。故热传递稿 (3) 给
$$
      \tfrac12\partial_{\log t}\|w_{i,t}\|^2
                           \ge\lambda\|w_{i,t}\|^2-o_\omega(1)
$$
且误差一致。先在该紧段积分，$s-\epsilon$ 端用收缩，取超滤后再送 $\epsilon\downarrow0$ 和 $\lambda\uparrow\lambda_*$。这证明 (1)，避免将超滤和积分直接交换。由约化，伴随在补上也有同样界。

## 紧性

固定 $0\le\sigma<\lambda_*$，$X_i\to_\omega X$。若点源 $w_i$ 具有共同上盖 $\|E_u w_i\|\le C(1+u)^\sigma$，则存在 $w\in\mathcal I_\sigma(X)$ 使
$$
 \boxed{\quad
       f(M_i) w_i\longrightarrow_\omega f(M)w
                     \quad\text{内部强收敛}
 \quad}                                                             \tag{2}
$$
对每个连续且无穷端快降的 $f$。若调和波 $z_i$ 具有共同上盖 $\|L_r z_i\|\le C(1+r)^\sigma$，则存在 $z\in\mathcal D_\sigma(X)$ 使
$$
 \boxed{\quad
       g(\Lambda_i) z_i\longrightarrow_\omega g(\Lambda)z
                     \quad\text{内部强收敛}
 \quad}                                                             \tag{3}
$$
对相同的窗类成立。闭端上的窗允许在零不消失。

确实置
$$
     W_s=e^{s^2 Q/2}e^{-H/(4s^2)}w,\qquad
     V_s=e^{-s^2Q/2}z .
$$
对每组原列，$s\ge1$ 时 $\|W_s\|\le C' s^\sigma$，$s\le1$ 时 $\|V_s\|\le C' s^{-\sigma}$。前者将 $e^{-m^2/(4s^2)}$ 按 $s$ 倍的余弦时间在 $j\le s|t|\le j+2$ 作分片。对应各阶质量快降窗上盖 $C_l e^{-7j^2/8}(1+m/s)^{-l}$，每个片支在 $\Lambda\le(j+2)/s$。正权的损耗可求和。后者直接对长度分段。还成立
$$
          W_r=\mathcal T_{r,s}W_s,\qquad V_s=\mathcal T_{r,s}^* V_r
                                      \qquad(0<r<s).
$$
第二式先在有限长度输入配对，热核的余弦积分逐项用调和性，长度端费用按所给多项式上盖即可。固定 $r$，$W_r$ 在正交补的范数由 (1) 至多 $C(r/s)^{\lambda_*}s^\sigma$，故送 $s\to\infty$ 给强副本内的像。对 $V_s$ 反向送 $r\downarrow0$。

去掉 $W_s$ 的正权后得到全部固定时间的质量热波强收敛。用一个正热时在任意有限质量段撤热，极限在各段相容，给 $w$，共同上盖由连续平台及单调极限保留。以此取快降尾得 (2)。原点支撑按每枚余弦窄窗及长度连续截断传递。对 $V_s$ 用固定长度段撤权得 (3)，余弦传播用稍大的长度窗读取，与强列相配给极限调和性。以上未预先指定内部向量的静止角。特别，(2) 允许将静止自旋的谱尾在固定光滑质量窗上**一致**撤掉。按 03 强副本稿，固定 Lorentz 变换强传递，在外动量的正紧质量段取静止旋转的谱筛选即得。靠零质量段由强收敛及极限无零质量撤去。此结论是谱尾紧，不是整个源精确属于某个固定自旋带。

[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
