# 用邻域响应控制早段的标记漂移

以下为有限表计算。与[分段漂移 (7)](record.md)一样，先选每段起点的较小响应。这里在参考概率中保留标签本身，同时加入邻域的正响应。于是参考漂移有**逐路径**的局部积分上界。用了[任意非负源的相对三阶界](source.md)，不需要响应的逆矩。

## 条件

按体积 $v$ 计细胞，$\xi=(\xi_X,\xi_Y)$ 为两层物理密度，允许各除一固定正数。$F$ 是两层正源，配平记录使 $E_t F=0$。记
$$
 r_t(i)=E_t[F\xi_i],\qquad
 g_t(i)=\min_e d_e(t) r_t^e(i),\qquad H(t)=A^{-1}E\sum_i v g_t(i),
$$
其中 $A=E F^2$，$d_e(t)>0$ 为确定系数。测量的第 $j$ 个方向为
$$
 V_t(j)=v_t(j)\cdot(d(t)\xi_j),\qquad
 \|v_t(j)\|_2=1,\qquad
 v_t(j)\cdot(d(t) r_t(j))=0.
$$
$d$ 作为对角矩阵作用，$v_t(j)$ 的两分量符号相反。观测为 $dZ_j=\sqrt{\epsilon v}V_t(j)dt+dW_j$。创新记 $B$。取 $\beta_t=\max_e d_e(t)$，在 $0<r\le t\le 2r$ 上假设 $d_e(r)\asymp d_e(t)$。后面也用 $d_e(s)\le C d_e(t)$ 对所有 $s\ge t$。

固定小盒尺度 $h\ge1/R$，令
$$
         l_{ij}=1\vee(h/d_{ij})^b,\qquad
               d_{ij}=\max(1/S,\|x_i-x_j\|_\infty).
$$
$b<3/4$。只须下述局部前提，对 $d_{ij}\le C_M h$ 在当前真实后验中有
$$
          |\kappa(F,\xi_{i,e},V_t(j))|
             \le C_M l_{ij}[\beta_t r_t^e(i)+g_t(j)].             \tag{1}
$$
它由[任意源 (3)](source.md)及 $|v_t|\cdot(d r_t)\le 2 g_t$ 得到，只要当前单位下的条件振幅在各局部距离 $d$ 上由 $C_M (1\vee(h/d)^b)$ 控制。

用 $i$ 标记位置，额外的 $z$ 在距 $i$ 为 $4h$ 至 $6h$ 的细胞中均匀抽取，记该条件律 $\pi_i$。$B_i$ 为半径 $Mh$ 的邻域与观测区的交，可含取整的粗胞，$M$ 固定。写
$$
             b_j=l_{ij}+l_{zj},\qquad W_j=b_j^2 .
$$
下列局部和均有一致常数，$l,j\in B_i$，
$$
 \begin{aligned}
  \sum_{j\in B_i} v b_j l_{lj}&\le C_M h^3,\qquad
      \sum_{j\in B_i} v W_j\le C_M h^3,\\
  \sum_{l\in B_i} v W_l l_{lj}&\le C_M h^3,\qquad
      \sum_{i:j\in B_i}v E_{\pi_i} W_j\le C_M h^3 .
 \end{aligned}                                                      \tag{2}
$$
前三式用 $3b<3$、Hölder 和球的行和，末式用壳上抽取的密度至多 $C h^{-3}$ 与列和。

## 参考概率

取 $e_l$ 为给定 $\mathcal Z_r$ 时 $g_r(l)$ 的较小层，平手任选。对 $t\in[r,2r]$ 定义
$$
 \begin{aligned}
     X_l(t)&=d_{e_l}(r)r_t^{e_l}(l),\\
     P_t(i,z)&=X_i(t)+h^{-3}\sum_{l\in B_i}v W_l X_l(t),\\
     D_r&=\sum_i v E E_{\pi_i} P_r(i,z).
 \end{aligned}
$$
$X_l(t)\ge c g_t(l)$，且均为正鞅。由 (2)，$A H(r)\le D_r\le C_M A H(r)$。在标签、目标和第一段至 $2r$ 的记录上，以
$$
                   v\pi_i(z)\,P_{2r}(i,z)/D_r
$$
相对原记录定义参考概率。其在本段令 $dB_j=dB_j^0+\sqrt{\epsilon v}\,\alpha_j^0dt$。则 **每条记录上**
$$
                 \sum_{j\in B_i}v b_j|\alpha_j^0(t)|
                                  \le C_M h^3 \beta_t .            \tag{3}
$$
确实，$X_l$ 的布朗系数除去 $\sqrt{\epsilon v}$ 后由 (1) 上盖于
$$
                   C_M\beta_t l_{lj}[X_l(t)+g_t(j)].
$$
含 $X_l$ 的部分先按 $j$ 求和，用 (2) 首式得 $C_M\beta_t h^3 P_t$。含 $g_t(j)$ 的部分，参考中的本点贡献有 $b_j l_{ij}\le W_j$，平均贡献有 $b_j h^{-3}\sum_l v W_l l_{lj}\le C_M W_j$。因而这部分也至多为 $C_M\beta_t h^3 P_t$。除以 $P_t$ 即得 (3)。

## 任意目标标记

若另一个标签概率在相同资料上按体积和 $\pi_i$ 的密度为 $\eta_{2r}(i)/(A H_*)$，并且
$$
                   0<\eta_{2r}(i)\le D_* g_{2r}(i),
$$
则它相对参考概率的密度至多 $C_M D_* H(r)/H_*$。在该概率下写 $dB_j=d\widetilde B_j+\sqrt{\epsilon v}\,\alpha_jdt$。由[分段漂移 (7)](record.md)的指数鞅证明，
$$
       \epsilon E_*\int_r^{2r}\sum_j v |\alpha_j-\alpha_j^0|^2dt
                   \le 2\log(C_M D_* H(r)/H_*).
$$
于是
$$
 \boxed{\quad
 \epsilon E_*\int_r^{2r}\sum_{j\in B_i} v b_j \beta_t|\alpha_j|dt
 \le C_M\left[\epsilon h^3 r \beta_r^2
     +\sqrt{\epsilon h^3r\beta_r^2 \log(C_M D_* H(r)/H_*)}\right].
 \quad}                                                            \tag{4}
$$
这是 (2)–(3) 及 Cauchy 的直接结果。$D_*$ 可随这一段和目标时刻改变。相邻各段不要求使用相同参考概率。实际目标下的 $\widetilde B$ 始终用自己的密度鞅定义，不按参考概率更换。

若取原来的等精度记录，在末端小盒单位下 (4) 可以替代[分段漂移稿](record.md)早期对 $\alpha^0$ 的估计。更一般的应用见[分层精度](calibrate.md)。
