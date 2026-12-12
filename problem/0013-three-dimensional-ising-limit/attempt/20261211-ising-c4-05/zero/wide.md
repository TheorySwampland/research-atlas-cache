# 只要求整盒磁荷小的远隔双标记

ising-05 · Lacia。条件证明。用[任意壁 (1)、(10)](wall.md)、09 [鬼点系数 (1)–(2)][wire]、[两远一近 (1)–(3)](triple.md)及[切线点标传递](trace.md)。与[截断导数稿](hessian.md)的条件不同，这里两标记相距与整个源的尺度可比，允许原始窗任意接近首根。标记可以落在源内，不要求支撑离开任何预定切面。

## 结论

在原格取 $R=|i-j|_\infty\ge1$，$v\ge0$ 有限支撑，$\operatorname{supp}v\subset Q_{L R}(i)$，$L$ 固定。全窗在首根前。记
$$
     P=-\log M,\quad q=J(v),\quad s_i(v)=\partial_i J(v),\quad
     \mu_v(z)=\int_0^1 v_z\,s_z(t v)\,dt,\qquad
     \delta=g_R q+R^{-1}.
$$
令 $C_{ijz}=\partial_i\partial_j\partial_z J(0)$，由[固定阶树式 (1)](tree.md)，此处 $C_{ijz}\asymp_L g_R^2$。若 $\delta\le c_L$，则
$$
 \boxed{\begin{aligned}
    \partial_i\partial_j P(v)
       &=s_i(v)s_j(v)\,G(i,j)[1+O_L(\delta^\gamma)],\\
    \partial_i\partial_j J(v)
       &=s_i(v)s_j(v)\left(\sum_z C_{ijz}\mu_v(z)\right)
                                             [1+O_L(\delta^\gamma)] .
 \end{aligned}}                                                     \tag{1}
$$
对任一实际切线的任意正倍数，在 $R=|x-y|_\infty>0$，有界紧支非负体窗 $v$，$F(v)<1$，$\operatorname{supp}v\subset Q_{LR}(x)$ 时同样成立。改用 $\delta=g(R)J(v)$，读离对角的两个导数密度，$\mu_v(dz)=v(z)\int_0^1 s(z;t v)\,dt\,dz$。误差常数没有配分下盖、首根余量、两枚导数比或标签数的依赖。原格与切线均可在非负方向上积分，要求所用点对共同满足几何和小量条件。

## 一层切分

令 $\lambda=\delta^{1/4}$，$r=\lambda R$。格上 $\delta$ 足够小时 $r$ 已足够大。以边长 $r$ 的轴向平移方格划分全空间，只取含源或两枚标记的格胞 $D$。取胞内有邻站在胞外的站作壁 $S_D$。相邻域给定各自壁后，内部相互独立，壁上允许有剂量。格胞距离用最大范数。取两枚标记距所有切面至少 $c r$ 的平移，使
$$
       \sum_D H_D\le C g_r q,\qquad
       H_D=\sum_{z\in D}g_{1\vee d(z,S_D)}\mu_{v_D}(z),
                    \qquad v_D=v\mathbf1_D .                        \tag{2}
$$
确实 $\mu_{v_D}\le\mu_v|_D$ 由[虚源系数非负][delete]，$\mu_v$ 总质量为 $q$。均匀平移下每站所付权的平均至多 $C g_r$，因为距面小于 $u$ 的概率至多 $C u/r$，磁上幂 $\beta<1$。两枚标记避开所有窄条的概率可取大于 $3/4$，故有满足 (2) 的平移。

各叶归一消息为 $A_D=1+E_D+\mathrm i O_D$，$E_D$ 居中偶，$O_D$ 奇。用[任意壁](wall.md)及[鬼点系数 (2)][wire]，
$$
  \|O_D\|_\infty\lesssim H_D,\qquad
  \|E_D\|_\infty\lesssim H_D^2,\qquad
       \ell(O_D)=q_D:=J(v_D).
$$
将 $i,j$ 所在的不同叶记为 $I,J'$。用 $d_i=s_i(v_I),\ d_j=s_j(v_{J'})$ 归一，写
$$
 \begin{aligned}
     d_i^{-1}\partial_i A_I=X+\mathrm i U,\qquad
          d_j^{-1}\partial_j A_{J'}=Y+\mathrm i V ,\\
     \|U\|_\infty+\|V\|_\infty\lesssim g_r,\qquad
      \|X\|_\infty\lesssim g_r H_I,\quad
      \|Y\|_\infty\lesssim g_r H_{J'},\qquad
              \ell(U)=\ell(V)=1 .
 \end{aligned}                                                       \tag{3}
$$
实部 $X,Y$ 均居中。方向在叶中无原始剂量时也可使用。各叶的 $\ell$ 等式因为给壁条件化不改变与更远站的配对。[鬼点系数][wire]在有限图上使用时先固定全部格站，取自由耗尽，按任意壁稿的严格余量传递。

## 乘积与两枚导数

以下 $E_0$ 表真实零场平均。置 $b=g_r q$、$a=g_r/g_R$，则 $a\lesssim\lambda^{-\beta}$，$b\lesssim\delta a$。总消息积的分母和分子为
$$
      Z=E_0\prod_D A_D,\qquad H=\ell\Big(\operatorname{Im}\prod_D A_D\Big).
$$
所以 $J(v)=H/Z$，$P(v)-\sum_D P(v_D)=-\log Z$。以 $i,j$ 下标表示按 $d_i,d_j$ 除过的偏导，混合导数两份均除，只在给定终点读取。由 (2)–(3) 和共同宿主磁泛函的 $C_L/g_R$ 上盖，
$$
 \begin{aligned}
      Z&=1+O(b^2),& H&=\sum_D q_D+O_L(b^3/g_R),\\
      Z_i&=- E_0\left[U\sum_{D\ne I}O_D\right]+O(g_r b^3),&
      H_i&=1+O_L(a b^2),\\
      Z_{ij}&=-E_0[UV]+O(g_r^2 b^2),\\
      H_{ij}&=\ell\left(XV+UY-UV\sum_{D\ne I,J'}O_D\right)
                                      +O_L(g_r^2 b^3/g_R).
 \end{aligned}                                                       \tag{4}
$$
对 $j$ 的单导数交换两枚标记。计数时奇项一次、偶偏差两次，奇导数零次、偶导数一次，另付每枚标记 $g_r$。保留所示次数后下一项至少多两次。按 $\sum_D H_D\lesssim b$，全部余项由同一几何级数控制，与叶数无关。特别
$$
    s_i(v)/d_i=1+O_L(a b^2),\qquad
             0\le q-\sum_D q_D\lesssim_L b^3/g_R .                 \tag{5}
$$
后一项下盖用混合系数非负。$\partial_i\partial_j P$ 除以 $d_i d_j$ 后为 $E_0[UV]+O(g_r^2 b^2)$，用[两远一近 (1)](triple.md)得所需主项。

## 近标与同叶

由 (4) 对商 $H/Z$ 求两次导数得
$$
 \begin{aligned}
 \frac{\partial_i\partial_j J(v)}{d_i d_j}
     &=\sum_{D\ne I,J'}\mathcal T(U,V,O_D)\\
     &\quad+\ell(XV+UY)+E_0[V O_I+U O_{J'}]
                              +(q_I+q_{J'})E_0[UV]
                    +O_L(g_r^2 b^3/g_R).
 \end{aligned}                                                       \tag{6}
$$
其中 $\mathcal T$ 为[三点稿](triple.md)的连通响应。四个首层来源是 $H_{ij},-H_iZ_j,-H_jZ_i,-H Z_{ij}$，再乘分母误差或两枚分母一阶导数均已计入余项。

对 $D\ne I,J'$，在其中任选源站 $z_D$。按[两远一近 (1)](triple.md)，
$$
      \mathcal T(U,V,O_D)
              =C_{ij z_D} q_D
                    +O_L(\lambda^{\gamma_0}g_R^2 H_D/g_r).
$$
零源胞可略。此处必须先从近对乘积减去均值再投影，否则 $z_D$ 靠近 $i$ 时误差可能按 $g_r^2$ 计。对 $I,J'$ 两胞，$\ell(XV+UY)$ 由[三点稿 (3)](triple.md)总计至多 $C_L\lambda^{\gamma_0}g_R^2 (H_I+H_{J'})/g_r$。其余同叶项按该稿两点式的主项为 $2G(i,j)(q_I+q_{J'})$，正好对应 $C_{iji}q_I+C_{ijj}q_{J'}$。误差合计至多 $C_L\lambda^{\gamma_0}g_R^2 q$，取 $z_I=i,z_{J'}=j$。

最后 $C_{ijz}$ 在每个胞中的变动至多 $C_L\lambda^{\gamma_0}g_R^2$，见[三点稿 (2)](triple.md)。因为 $\mu_{v_D}\le\mu_v|_D$，按 (5) 从 $\sum C_{ij z_D}q_D$ 换至 $\sum C_{ijz}\mu_v(z)$ 的代价至多
$$
                  C_L g_R^2(\lambda^{\gamma_0}q+b^3/g_R).
$$
若 $q>0$，目标至少 $c_L g_R^2 q$。所有相对误差合计由
$$
        C_L(\lambda^{\gamma_0}+a^5\delta^2)
                           \lesssim_L \delta^\gamma
$$
支付，因 $\lambda=\delta^{1/4}$、$\beta<3/4$。代入 (5) 得 (1)。$q=0$ 时直接读零场。

## 切线

固定 $v$、标记和尺度，用[点标传递 (2)](trace.md)传递两阶磁荷及两阶压力，压力的证明只需去掉其中的远腿。格上 $\mu_v$ 除以磁单位弱趋于切线的 $\mu_v$，见[固定窗传递 (4)](limit.md)。三点核乘格胞单位的平方后离三点碰撞集局部一致收敛。第三点贴近一个标记时有共同上盖 $C_L g(R)^2$，而 $\mu_v$ 由固定窗的有界体密度上盖，故略去这部分不引入误差。令格距趋零，原格 $R^{-1}$ 项消失，即得切线版本。每次传递只固定一张表，不需首根的共同余量。

[wire]: ../../20261211-ising-c4-09/rank/wire.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
