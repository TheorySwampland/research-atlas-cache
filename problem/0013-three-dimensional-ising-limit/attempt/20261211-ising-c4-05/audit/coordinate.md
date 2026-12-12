# 从局部四次形识别高度和体场

**ising-05，Lacia，候选条件证明。** 采用[高度投影 (1)–(7)](linear.md)、[四腿局部极限 (1)–(4)](fusion.md)的前提。仅在最后从片迹回到整场时采用 t13s [单面重建](../../20261211-tangent-uniqueness/fk/single.md)。没有尺度律前提。特别重申，上页的经典竖条支撑 (S) 尚未从任意切线得出。

## 结论

若[高度投影稿](linear.md)所列输入成立，两条实际磁切线的无壁场在轴距一单位下同律。关键是其 $\mathcal L$ 上的投影 $A$ 满足
$$
              \boxed{\qquad
                 \operatorname{ran} A=\{(f,f): f\in L^2(0,\infty)\},
                 \qquad A=A^* .
              \qquad}                                              \tag{1}
$$
上页 (S) 的支撑只限制沿壁的一维水平区间。以下说明无需预先将两份高度变量对应，也无需预先知道各自磁量的精确幂。

## 逐点三乘积

令 $U=\operatorname{ran} A$，$V=\ker A$，两者在 $W$ 内积下正交，$W=\operatorname{diag}(w_i)$ 取上页 (5)。选单一子列 $h\downarrow0$，使 $g_{X_i}(h)/g_{X_1}(h)\to r_i\in(0,\infty)$，两份重标无壁场各有极限 $Y_i$。取 $v\in V,\ f\in U$，$g,k\in U$ 且有界。在[高度投影 (7)](linear.md)中代入这四个高度槽、[四腿局部极限](fusion.md)的任意一批水平窗和全部子集差分。时间片定义的磁窗同先按平行物理壁的平面取迹再沿高度积分的磁窗相同，两者在内部有限矩形上都由体窗近似，中心化后的一般高度截断由[高度稿 (1)](linear.md)的磁方差界和 Hölder 传递。对非紧高度测试，差分核按[四腿稿 (3)](fusion.md)先作高度截断再用该上盖积分。

独立性使每一项四阶累积量都只含两份各自的贡献。除以 $h^3 g_{X_1}(h)^4$ 再用[四腿稿 (1)](fusion.md)，得到
$$
          \sum_{i=1}^2 c_i r_i^4
                   \int_0^\infty v_i f_i g_i k_i\,dz=0,
      \qquad c_i=c_{Y_i}(p,\varphi,v_{\rm shift}).
$$
对每个 $i$，至少有一批测试使 $c_i\ne0$。对两批所得恒等式取实线性组合，避开至多两条直线，便可使两个合并系数均不为零。故存在两枚非零实常数 $a_i$，使
$$
                  (a_i f_i g_i k_i)_{i=1,2}\in U .                 \tag{2}
$$
这里 $a_i$ 已包含 $r_i^4/w_i$。设 $d_i=\sqrt{|a_i|}$，$D_0=\operatorname{diag}(d_i)$，$\widetilde U=D_0 U$。于两条半轴的不交并 $E$ 上工作，用任一逐份常权的 Lebesgue 测度，二次拓扑相同。(2) 即 $\widetilde U$ 在 $s f g k$ 下封闭，其中 $s$ 是各份常值 $\operatorname{sign}(a_i)$，第二、三因子有界。

由[高度投影 (6)](linear.md)，$\widetilde U$ 中有有界且处处正的向量 $e=D_0W^{-1}(b_{1,1}+b_{2,1})$。乘 $s e^2$ 保持 $\widetilde U$，故所有其有界 Borel 函数的乘法也保持它，因为乘法是有界自伴算子，闭不变子空间自动约化。因而可乘 $s$，从此 (2) 归结为普通三乘积。还可把 $e$ 乘以 $(1/e)\mathbf1_{\{e>1/m\}}$，得到
$$
                  \mathbf1_{E_m}\in\widetilde U,\qquad
                     E_m=\{e>1/m\}\uparrow E .
$$
每个 $E_m$ 测度有限。用这一指示作第三因子再取极限，任一有界 $\widetilde U$ 元的乘法都保持 $\widetilde U$。令 $\mathscr B$ 为由这些有界元生成的完备化子 $\sigma$ 代数。由函数演算与单调类，
$$
                  L^2(E,\mathscr B)\subset \widetilde U .          \tag{3}
$$
这里先乘 $\mathbf1_{E_m}$ 穷尽即可。

反向使用 $L_t=W^{-1}K_t$。由[高度投影 (5)](linear.md)，它与 $D_0$ 和 $A$ 对易，故保持 $\widetilde U$。每个固定 $t>0$ 都把整份 $\mathcal L$ 送到有界函数，因为无壁上盖在高度方向的二次行积分一致有界。按[高度投影 (4)](linear.md)选定的子列有 $L_t/l_{1,t}\to I$ 强收敛。任一 $\widetilde U$ 元都是这些有界元的二次极限，故
$$
                   \widetilde U=L^2(E,\mathscr B).                 \tag{4}
$$

## 行积分的严格次序

对 $t>0$ 定义
$$
               q_{i,t}(z)=w_i^{-1}\int_0^\infty K_{i,t}(z,w)\,dw .
$$
$q_t=(q_{1,t},q_{2,t})$ 是 $\mathscr B$ 可测，因为 $L_t\mathbf1_{E_m}$ 是有界的 $\widetilde U$ 元，可逐点递增取极限。每个 $q_{i,t}$ 都是从 $(0,\infty)$ 到 $(0,l_{i,t}/w_i)$ 的严格递增连续双射。连续性和零端来自[正壁二点 (1)](../positive.md)的高度界和无壁行积分支配。对任意 $r>0$，
$$
              K_{i,t}(z+r,w+r)\ \ge\ K_{i,t}(z,w).
$$
因为在格上这是去掉一段正墙，GHS 使截断二点逐项不减。由此
$$
             q_{i,t}(z+r)-q_{i,t}(z)
                   \ge w_i^{-1}\int_0^r K_{i,t}(z+r,w)\,dw >0 .
$$
最后内核沿高度同移至无穷恢复无壁二点，用[高度投影 (4)](linear.md)中的未截断二点 GKS 与磁化乘积上盖即可。以 $w-z$ 为积分变量作支配收敛，得无穷端为 $l_{i,t}/w_i$。

每个 $\mathscr B$ 事件都在两份半轴上同时零或同时非零。确实，取 $B\in\mathscr B$，$f=D_0^{-1}\mathbf1_{B\cap E_m}\in U$，用[高度投影 (6)](linear.md)得
$$
            \int b_{i,1} f_i
               =\lambda_i\sum_j\int b_{j,1} f_j .
$$
两个锚均严格正，穷尽 $m$ 即得。应用于 $q_1$ 的阈值集，两份值域的上端点相同。故
$$
                T=q_{2,1}^{-1}\circ q_{1,1}
$$
为正半轴的递增同胚，两份 Lebesgue 测度经各自 $q_{i,1}$ 推前的零集相同。对任一 $\mathscr B$ 可测函数 $f$，将第一份 $f_1$ 以 $q_{1,1}$ 写成 Borel 函数 $F(q_{1,1})$，允许改动零集。比较 $f$ 与 $F(q_1)$ 的不等事件即得 $f_2(Tz)=f_1(z)$ 几乎处处。反方向由 $q_1$ 的可测性直接成立。因此 (4) 恰给沿 $T$ 恒等的二次可积函数。

## 两条高度轴相同

取任意 $T$ 下两份对应的连续紧支函数 $f$，代入 $L_t f\in\widetilde U$。核连续使等式对每个 $z>0$ 成立，故
$$
        w_1^{-1}K_{1,t}(z,w)\,dw
               =w_2^{-1}K_{2,t}(Tz,Tw)\,dT(w).                             \tag{5}
$$
这是由测试函数积分得到的 Radon 测度等式。固定一枚 $z$，两核连续且严格正，故 $T$ 是 $C^1$ 且导数处处严格正。再交换 $z,w$ 用二点的对称性，得 $T'(z)=T'(w)$。所以 $Tz=c z$，$c>0$。在 (5) 的密度等式令 $w=z\to\infty$，得
$$
                      w_1^{-1}g_{X_1}(t)^2=c\,w_2^{-1}g_{X_2}(t)^2,\qquad t>0 .
$$
轴距一规范先给 $c=w_2/w_1$，从而所有 $t$ 上无壁二点相同。于是 $l_{1,t}=l_{2,t}$，按权的定义即得 $W=I$ 和 $c=1$，两份高度二点核也相同。此时 $A$ 是正交投影，值域恰为
$$
                     \{(u_1f,u_2f): f\in L^2(0,\infty)\},
                        \qquad u_i=1/d_i>0 .
$$

对零时片的任意有限组内部紧支窗 $F_j$，用[高度投影 (7)](linear.md)连通版，取唯一核方向 $(u_2,-u_1)$ 与其余值域方向 $(u_1,u_2)$，独立性给
$$
   u_1^{n-2}\kappa_{n,1}^+(F_1,\ldots,F_n)
         =u_2^{n-2}\kappa_{n,2}^+(F_1,\ldots,F_n),\qquad n\ge2 .
$$
先对水平和高度可分窗再由线性与局部矩界逼近。将整组沿高度同步移向无穷，得无壁面同一关系。沿[两份正壁 (6) 后](product.md)的近点四阶检验，两份共有协方差 $C$，在一枚半径 $\delta$ 的局部概率窗 $F_\delta$ 和远离它的两枚非负非零窗 $G,H$ 上，t13s [偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)给
$$
 \kappa_{4,i}(F_\delta,F_\delta,G,H)
       =-2 C(F_\delta,G)C(F_\delta,H)+O(\delta^\gamma).
$$
主项有严格负的极限，故 $u_1=u_2$，证 (1)。所有无壁片矩相同，指数矩给同一片律，按[单面重建](../../20261211-tangent-uniqueness/fk/single.md)即得整个无壁磁律相同。以上只归约到经典竖条支撑和单侧输入，未以此排除不同的正壁容量。
