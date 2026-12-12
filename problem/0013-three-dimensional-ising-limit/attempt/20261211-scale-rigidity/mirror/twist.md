# 严格低于一的扭率只可能来自向量

用[相邻时空片 (1)](tile.md)及其候选前提，沿用[光线稿](ray.md)的坐标和 Poincaré 约定。这里扭率指所假设的点型能带幂 $d$ 与秩 $j$ 之差，不假定有真正伸缩生成元。结论仅对题定最近邻临界磁场的实际纯磁切线。

## 降到一阶

<!-- dag
id: mirror-strip-twist
claim: 取中心化、真菱形局域、Poincaré 协变的 Hermitian 对称无迹张量，秩 j 至少为二，允许额外空间赝符号。若短距点型能带阶为 j 加 β，二分之一小于 β 严格小于一，则最高光向分量的整线积分在有界能带内消失，原场必为一阶同型向量的 j 减一次无迹对称导数，后者能带阶至多一加 β。
use: [mirror-strip-hierarchy, mirror-primitive-local, mirror-helicity-lowering]
-->

取秩 $j\ge2$，$1/2<\beta<1$，$d=j+\beta$。设 $V$ 是中心化、Poincaré 协变的 Hermitian 对称无迹张量，允许反射附加统一赝符号。假定[相邻片稿](tile.md#设定)的两项点型前提，包括实光滑涂抹闭包的真菱形从属。另用[光向原函数](primitive.md)、[最高静止自旋](lower.md)关于真磁场生成、无非真空零质量扇区等的前提。结论为
$$
   \boxed{\quad V=\operatorname{STF}\nabla^{j-1}Y,\qquad
           \|\Pi(L)Y(0)\Pi(L)\|\le C L^{1+\beta},\quad L\ge1 .
          \quad}                                                     \tag{1}
$$
$Y$ 是一阶局域向量，保留原翻号及附加反射符号。

证明只改[整线估计](ray.md#先推进再换单位)。固定外带宽 $L$，$W=V(n,\ldots,n)$，$n=\partial_v$。对实光滑紧支 $\chi$ 及长度 $T\ge2$，先作傅里叶变换在外带横动量差范围内恒一的横向 Schwartz 涂抹，再把 $u=0$ 换成宽 $r^2/T$ 的小窗，令
$$
          r=T^{-1},\qquad \rho=r/T.
$$
在 $T$ 长的 $v$ 段上总误差至多 $C_L r^2$。对横向测试的一个固定长度片切成 $N\asymp1/r$ 子窗，作 $(u,v,y)\mapsto(u/\rho,\rho v,y)$ 的推进，再以 $r$ 为长度单位。变换后的物理带宽为 $E\le C_L T$，可取 $E=C_L T\ge N$，且 $r\sqrt N$ 有界。每个小窗是单位三维涂抹，提出的系数为
$$
            T r\, \rho^j r^{-d}=T^{1-j} r^{1-\beta}.
$$
由[相邻片稿 (1)](tile.md#候选上盖)，取对角期望再取上确界，横向长度片按 Schwartz 半范数求和，得
$$
 \begin{aligned}
  \left\|\Pi(L)\int\chi(v/T)W(0,v,0)\,dv\,\Pi(L)\right\|
      &\le C_{L,\epsilon}\left[T^{-2}
             +T^{1-j}r^{1-\beta}T^\epsilon(T+T^{d-2})\right]\\
      &\le C'_{L,\epsilon}\left[T^{-2}+T^{1-j+\beta+\epsilon}
                                           +T^{2\beta-2+\epsilon}\right].
 \end{aligned}                                                       \tag{2}
$$
取 $0<\epsilon<1-\beta$ 即有严格负幂。这里 $N\le E$，相邻片证明的根层外端可直接逐根付常数。全部结论对更短起始单位 $h\le1$ 一致。若用[保留磁幅的单位](third.md#三阶也可降)，$r^{-d}$ 是相应换元系数的上盖，(2) 同样成立。

按[半线原函数 (1)–(4)](primitive.md)，降一阶后的能带点型上盖仍成立。排除类空对易子的零面残项时只需 $(\beta+\beta_X)/2<1$ 和 $j-1\ge1$，故仍适用。其后[静止谱 (2)–(5)](lower.md)只用多项式增长、无零质量和局域性，给低一阶的真张量。反复至 $j=1$ 即得 (1)。没有在 $\beta=1$ 上使用 (2)，该端点没有负幂。

## 磁偶扇区

<!-- dag
id: mirror-spin-even-gap
claim: 在三维临界实际磁切线上，磁偶局域无迹对称真张量或赝张量，秩 j 至少为二，若能带阶严格低于 j 加一则必为零。相应欧氏球内任意磁偶读数若只含角动量不低于 j，则传到大球外有任意严格低于 j 加一的幂衰减，固定倍分离后适用内外一次绝对矩。尚未含端点。
use: [mirror-strip-twist, ../../20261211-conformal-locality/fold/vector.md, mirror-spin-insertion, boost.md#从传递慢的区间产生局部插入]
-->

若 $V$ 另为磁翻号偶，则在上述前提下 $V=0$。只要能带阶严格低于 $j+1$，就可先取稍大的 $\beta\in(1/2,1)$ 满足点型上盖，故下界是 $j+1$。

确实在 (1) 中，$Y$ 为真向量时取 $A=Y_1$，赝向量时取 $A=Y_0$。均为磁翻号偶、第一轴反射奇。按[二阶识别中的有界替换](identify.md#只在固定正高度比较)，取一枚实光滑的单位积分概率窗保持第一轴反射，支在 $r$ 小菱形，所得涂抹可在真空上以任意逆幂误差换成同字符有界局域元，范数至多 $C_\epsilon r^{-1-\beta-\epsilon}$。再用 [t16x 欧氏替身 (2)][real] 及 t16w [偶单镜 (1)][mirror]。该原格式在实际切线的固定内外支撑上成立，先对有界连续柱取极限再投影字符及二次稠密逼近，真面可取薄层逼近。若固定外部平面高度为一，则与该平面任意二次单位读数的配对上盖为
$$
              C_\epsilon r^{-1-\beta-\epsilon}
                         \,r\,\frac{g(1)^2}{g(r)^2}
                      \le C'_\epsilon r^{2\alpha-\beta-\epsilon}
                        \longrightarrow 0 ,
$$
其中 $g(1)/g(r)\le C r^\alpha$，$\alpha>1/2$，$\epsilon$ 充分小。故 $e^{-D}A(0)\Omega=0$。取消正高度阻尼，平移涂抹后由真空分离给 $A=0$。旋转推进使整个 $Y$ 消失。

现在取 $B_r$ 内读数 $F$，磁翻号偶，旋转类型只含 $\ell\ge j\ge2$。任取 $q<j+1$，则
$$
   \boxed{\qquad
    \|\mathbb E[F\mid\mathcal E_R]\|_2
              \le C_{j,q}(r/R)^q\|F\|_2,\qquad R\ge2r .
          \qquad}                                                    \tag{3}
$$
若 $R\ge 16r$，左侧可用上确界范数，右侧用 $\|F\|_1$。

反设，按[直和角阶紧化](spin.md#更高角阶与一次绝对矩)取余幂 $q>0$ 的峰值，得到一枚中心化非零、磁偶、具有某种有限角动量 $\ell\ge j$ 的欧氏插入，固定反演符号，短距薄壳上盖 $C s^{-q}$。按[正间隙构造](identify.md#欧氏相容插入)转到实时间，物理带宽 $L$ 上盖 $C L^q$。这里构造只用多项式壳上盖，不用磁翻号奇。真张量消失的结论排除它，因 $q<\ell+1$。回到欧氏、一次绝对矩及端点平滑与磁奇稿相同。注意 (3) 仍未给两镜偶通道**精确三次**上界或严格次奇异值，不能直接代入[存活秩稿](rank.md#结论)的条件版。[新的有限路径稿](stress.md)已另由次指数增长候选补足指定字符的端点。

[real]: ../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身
[mirror]: ../../20261211-conformal-locality/fold/vector.md
