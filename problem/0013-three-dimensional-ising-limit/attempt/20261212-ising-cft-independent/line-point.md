# 同列磁律产生直线上的两枚分离插入

沿[四站标定 (1)–(5)](line-site.md)，取固定物理高度 $z$，任一 $n/R\to z$。格上定义
$$
                 \boldsymbol\Psi_R(z)=\boldsymbol A(n)/k_R .
$$
结论是**分离插入**。任意有限个互异高度上的这些向量，与远离这批位置的带线体磁窗、分离磁点或[热标记](line-energy.md)的混合矩均有同列极限，连续于分离位置。记为 $\boldsymbol\Psi(z)$。在每个最近站有
$$
     \boxed{\qquad
       \sigma_{\theta}(n)/k_R\ \longrightarrow\
         \cos(\theta/2)\Psi_T(z)+\sin(\theta/2)\Psi_S(z)
                \quad (\theta=\pm\pi/4,\ \pm3\pi/4) .
        \qquad}                                                            \tag{1}
$$
相同意义下
$$
     \langle\Psi_i(z)\Psi_j(w)\rangle
              =\delta_{ij} H_{\mathcal L}(|z-w|),\qquad
        H_{\mathcal L}(t)>0\quad(t>0).                                     \tag{2}
$$
所有读数由 $X$ 及标架、探针约定决定。没有把 $\boldsymbol\Psi$ 当作线上有普通协方差的随机场。

## 换成磁窗

用[四站稿](line-site.md)的模板，$B_{h,R}$ 表其中尺度 $hR$ 的向量窗，但统一用磁单位 $u_R$。$B_{1,R}=\boldsymbol B_R$。在每个高度沿轴同步平移。$B_h$ 为极限场的相应读数。用 $i=T,S$，则
$$
     \Psi_i(z)=\lim_{h\downarrow0}
             \frac{B_{h,i}(z)}
                  {E[B_{h,i}(z)B_{1,i}(z)]}.                              \tag{3}
$$
先固定 $h$，再取格距极限，分母由[四站 (3)](line-site.md)有正下界，允许依赖 $h$。证明要给出 $h$ 的统一误差，而不只给某个远探针的相关比。

固定 $0<b\ll1$，取 $Kh\ll b$。两份内读数 $\boldsymbol\Psi_R$ 和 (3) 的格比值各与 $B_{1,R}$ 的对应分量配对为一。按[四站 (3)–(4)](line-site.md)，投到半径 $K'hR$ 的球层后二次范数至多
$$
                        C/p^{\mathcal L}(hR,R).
$$
第一份从固定层传出，第二份的 $u_R/u_{hR}$ 在分母中消去。将二者相减后投影至半径 $bR$ 的外部，得
$$
       \left\|E_\eta\!\left[\Psi_{R,i}(z)-
          \frac{B_{h,R,i}(z)}{E_\eta[B_{h,R,i}(z) B_{1,R,i}(z)]}
                           \ \bigg|\ {\rm out}_{bR}\right]\right\|_\infty
                            \le C_b h^\zeta .                               \tag{4}
$$
具体地先传至 $bR/D$，按[半球面秩一 (1)](fold-cone.md)每一输出在二次范数下距同一直线至多 $C_b h^\zeta$，本身范数至多 $C_b$。剩余与 $B_{1,R}$ 的配对泛函范数有统一界，因该窗二阶有界，而两输出的配对均为一。这使该泛函在拟合直线的单位方向上模至少 $c_b$，故两输出之差至多 $C'_b h^\zeta$。最后用留出的一步平滑及分隔性。分隔半径即使不在同一等比列上也可在中间保留完整等比层，两端各缩固定倍数，按准乘不改变误差阶。各份单独的条件上盖为 $C_b$。

在不交局部球内逐个使用 (4)，给出共同外部后格上条件独立，故误差可相加。线外的磁点按[线外磁点](line-spin.md#单点读数和角序)所用原格条件连续模，热标记按[单插入 (3)](../20261211-tangent-uniqueness/thermal/insertion.md)作同一替换，两步均不需要 E。余下只用[带线场极限](line-limit.md)。固定窗口后读数随高度连续，(4) 使收敛在分离紧集一致。由[四站 (5)](line-site.md)可扔掉另外两个角分量，(1) 遂由系数的正交分解给出。

## 严格正性与换尺

(2) 的张量结构由格上镜面和四分之一转动给出。取两个格高度 $0,n$，$n/R\to t$。在 $n/2$ 处作沿轴的时间反射，格上可过站或过键。后一种时所有穿越时间面的键仍为正，展开横跨权的同号正系数即得反射正性。取 $l=n/K_z$，使 $B_{l,T}$ 模板中心在高度 $n$，其中 $K_z>0$ 为原模板的轴坐标，宽度取小，使整个模板在 $n/2$ 以上。其与 $A_T(0)$ 的配对为 $k_l$。取下侧两个函数为 $A_T(0)$ 与该模板的反射。由反射 Cauchy 及普通 Cauchy，
$$
             E_\eta[A_T(0) A_T(n)]\ \ge\
                  k_l^2/E_\eta[B_{l,T}^2]\ \ge c k_l^2 .
$$
这里 $l\asymp n$。反向在两端投至 $n/4$ 壁，费用至多 $C k_n^2$。故
$$
       H_{\mathcal L}(t)\asymp \limsup_R(k_{tR}/k_R)^2
                          \asymp\liminf_R(k_{tR}/k_R)^2>0 .                 \tag{5}
$$

若磁单位由同一探针方差一给出，则比值实际存在。由 (4)，$\langle \Psi_T(0)B_{t,T}\rangle$ 是 $\lim_R (u_R/u_{tR}) k_{tR}/k_R$。由[换尺 (5)](limit.md)，
$$
        K_X^{\mathcal L}(t)=\lim_R k_{tR}/k_R
             =c_X(t)\langle\Psi_T(0)B_{t,T}\rangle>0 .                     \tag{6}
$$
连续且沿切线换尺满足乘法律。若另有同列 D，便是 $t^{-d_{\mathcal L}}$，对应线二点纯幂。这里没有把沿某一实际切线的比例极限推广为全格的纯幂。$D$ 未证。
