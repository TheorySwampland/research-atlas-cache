# 短距端球面密度的全阶幂对数展开

## 1　命题

沿用[奇异低场精确内核](wallsew.md)、[闭图](wallgraph.md)、[联合整性](irgraphmix.md)、[固定几何强核与双向界](../../20261211-ising-c4-05/globe/kernel.md)、[影子稿](entropyjumpshadow.md)所引固定端径向表示与离散谱及各自候选输入。以下为纸面候选。取指定实际固定端 $Q$，磁单位及 $X_v$ 按闭图稿，$d$ 为磁维数，$p_a=3-k_a>1$，$\delta_r v=(r^{p_a}v_a)_a$，$1<k_a<2$。允许 $v=0$。只对实际图中 $|v|\le M$ 作一致断言。

在 $Q$ 的单位球面 $L^2$ 空间取翻号偶部 $\mathcal H$，径向能量 $D$，谱投影 $P_\lambda$，$P_0$ 为常数投影。令 $R_v(r)$ 为 $r^dX_v(r\cdot)$ 在单位球面相对 $Q$ 的边际密度。指数表为
$$
      \Gamma=\{\lambda+n\cdot p:\lambda\in\operatorname{spec}D,\quad
                                     n\in\mathbb N_0^N\}.
$$
任取 $A>0$ 避开 $\Gamma$。则存在一致有界的有限列
$c_\lambda(v)\in P_\lambda\mathcal H,\ \lambda<A$，$c_0=1$，以及只依赖 $Q$、能级和多重指标的算子值多项式 $B_{\lambda n}$，使
$$
 \boxed{\quad
     R_v(r)=
        \sum_{\lambda+n\cdot p<A}
        (\delta_r v)^n B_{\lambda n}(\log r)\,r^\lambda c_\lambda(v)
                        +O_{L^2}(r^A).
      \quad}                                                        \tag{1}
$$
其中 $B_{\lambda 0}$ 是嵌入，次数至多 $|n|$。对数的产生要求沿途累计指数撞到球面谱。常数项约定为
$P_{\lambda+n\cdot p} B_{\lambda n}(0)=0$ 对 $n\ne0$。这一约定允许把不同来源的同次自由系数合到同一份 $c_\gamma$。估计对全部实半径 $0<r\le1$ 成立，系数不随截断升高而改变。

任取固定的有限张球面联合读数或单位球内光滑体窗磁多项式 $F$，也得到
$$
 E F(r^dX_v(r\cdot))=
  \sum_{\lambda+n\cdot p<A}
      (\delta_r v)^n B^F_{\lambda n}(\log r)\,r^\lambda c_\lambda(v)
                        +O_F(r^A).                                  \tag{2}
$$
联合面读数要求支在单位闭球，且在 $Q$ 下有足够高矩。式 (1) 不表示体积律有密度。未断言 $A\to\infty$ 时收敛。

## 2　单步算子

固定 $b>0$，球面 $S,U$ 分别在半径一和 $\exp(-b)$，在内面也用固定端的尺度单位。设 $L_b$ 为两面在 $Q$ 下相对边际乘积的联合密度。取低场系数 $z$，定义从外面密度到内面密度的算子
$$
   T_b(z)(U,S)=L_b(S,U)
   \frac{Z_Q(z\mathbf1_{B_1}\mid S,U)}{Z_Q(z\mathbf1_{B_1}\mid S)}.
$$
这里核对外面边际积分。由强核双向界以及联合整性和实轴负矩，对任意实紧段，该算子在 Hilbert–Schmidt 范数中各阶实可微，导数有界。在任一正紧段的 $b$ 上也一致。确实商的每阶导数在联合律下有任意有限次矩，换成乘积密度后的平方积分至多付 $\|L_b\|_\infty$。全程无须给倒数一个固定复盘。由内核和反演正性，
$$
  R_v(r e^{-b})=T_b(\delta_r v)R_v(r),\qquad T_b(0)=e^{-bD}.
                                                                    \tag{3}
$$
核的列积分是一，常数分量不动。$R_v(r)$ 一致有界于 $\mathcal H$，由闭图 (1)。对于任一 $b$，记 $T_{b,n}$ 为零点 Taylor 系数，按任意阈值截去 $n\cdot p\ge A$ 的部分后余项为 $O_{M,b,A}(r^A)$。

## 3　有限阶解递推及消除周期项

先固定 $b=1$。用 $x=\log r$，目标展开写成 $\sum_{\gamma<A} r^\gamma C_\gamma(x)$。取 $C_0=1$。按 $\gamma\in\Gamma$ 从小到大处理，匹配方程是
$$
    e^{-\gamma} C_\gamma(x-1)-e^{-D} C_\gamma(x)
       =\sum_{n\ne0} v^n T_{1,n} C_{\gamma-n\cdot p}(x),           \tag{4}
$$
不存在的项作零。非共振空间上按次数从高到低反解，因 $e^{-\gamma}-e^{-D}$ 在该处有有界逆。共振空间上取离散原函数，常项暂取零。对每个右侧单项分开做，所得特解加上自由常量 $c_\gamma\in P_\gamma\mathcal H$ 即得第 1 节的结构与次数界。若 $\gamma$ 不在谱中，自由项作零。

为验证误差，先由闭图 (1) 得 $R_v(r)-1=O(r^\epsilon)$，其中 $0<\epsilon<\min(\Gamma\setminus\{0\})$ 可取小。下述归纳中使相邻阈值间距严格小于 $\min p_a$，每步最多跨过一个指数，端点均在 $\Gamma$ 外。允许插入无指数步骤，首个阈值取上述 $\epsilon$。设已展开至阈值 $a$，余项 $O(r^a)$。新阈值为 $a'$。如有新指数 $\gamma$，再减掉 (4) 的特解乘 $r^\gamma$，所得 $W(r)$ 仍是 $O(r^a)$。由 (3) 得
$$
              W(re^{-1})=e^{-D} W(r)+O(r^{a'}).                   \tag{5}
$$
确实非零阶算子乘原余项至少付 $r^{a+\min p_a}$，而未保留的显式项指数严格大于 $a'$，足以吸收多项式。若没有新指数直接同理。

$D<a$ 的投影上倒迭代至 $r e^{-j}\to0$，终项按 $O(r^a)$ 界消失，几何和给 $O(r^{a'})$。$D>a'$ 的投影从 $[e^{-1},1]$ 向内正迭代，下一谱值严格大于 $a'$，亦得 $O(r^{a'})$。有共振时
$$
     r^{-\gamma}P_\gamma W(r)=H_v(x)+O(r^{a'-\gamma})
$$
其中 $H_v$ 是有界的一周期函数。这直接把 (5) 在同一相位上求和，初段和余项界对 $|v|\le M$ 一致。

还有必要用 (3) 对每个任意的固定 $b>0$。把当前展开代入，对 $r^\gamma$ 以下，所有多项式系数都必须逐个相等，否则首个不等的系数已大过剩余。对 $r^\gamma$ 的共振投影，有
$$
       H_v(x-b)-H_v(x)=P_b(x)+O(r^{a'-\gamma})
$$
其中 $P_b$ 是多项式。周期及有界性使其只能是常数，固定相位送 $x\to-\infty$ 后为精确等式。反复平移 $b$，有界性又迫使常数为零。因 $b$ 任意，故 $H_v$ 恒定，取为 $c_\gamma(v)$。这补全一步。新系数有共同上盖，归纳至 $A$ 得 (1)。不同截断相容性也由幂对数渐近的逐项唯一性得到。

## 4　普通磁测量的递推

对 $F$ 为有限面读数，令
$$
  G_F(z)(S)=E_Q\!\left[
       F\,\frac{Z_Q(z\mathbf1_{B_1}\mid S,U)}
                    {Z_Q(z\mathbf1_{B_1}\mid S)}\ \middle|\ S\right] ,
$$
$U$ 包含所用面。$G_F$ 对实 $z$ 有各阶 $L^2$ Taylor 估计，理由同第 2 节。对体窗多项式将每腿分层成平面窗，再按每腿高度积分。固定磁阶所用壁数固定，面矩由二点可积与 Wick 上盖一致，亦可直接用[联合整性第 3 节](irgraphmix.md)。精确内核给
$$
    E F(r^dX_v(r\cdot))=\langle G_F(\delta_r v),R_v(r)\rangle_Q .
$$
实轴相乘截断得到 (2)。对任意给定次数，每项上盖可统一到某固定张数的面及固定次范数，或固定磁阶和有界体窗系数。特别 $B^F_{\lambda 0}c=E_Q[F c(S)]$。本构造无需知道实际临界图有无内点。
