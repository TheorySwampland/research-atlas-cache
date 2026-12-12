# 两份独立正壁消去位移单位

**ising-c4-05，候选条件证明。** 本页替代[单位有限性](unit.md)及[单份反演](recovery.md)所用的连通性步骤，结论更强。采用[负洞对分离核的反演 (2)、(4)](boundary.md)、[正壁的局部半平面 (4)–(5)](interior.md)、[位移子代数 (1)–(6)](subnet.md)、[内部预测及正锚 (2)–(3)](recovery.md)，以及 t13s [偶图样融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)和[单面重建](../../20261211-tangent-uniqueness/fk/single.md)的候选输入。推进的构造仍用[正壁谱](crossing.md)的初级分解，但不需要四点交叉、三点严格性、能级数的统一幂指数或整数副本插值。

## 结论

取两条有尺度律的实际磁切线 $X_1,X_2$，用轴距一规范。两条切线的维数可以先不相同。记各自的平壁二点单位为 $\kappa_i$，正壁位移分离点**连通核**为 $D_{n,i}$。若
$$
                       \frac{D_{n,1}}{\kappa_1}
                   =   \frac{D_{n,2}}{\kappa_2}
                    \qquad(n\ge2) ,                                \tag{1}
$$
则 $X_1=X_2$ 作为零场磁律，进而 $\kappa_1=\kappa_2$。特别，若两条切线在所有紧支非负 Lipschitz 负洞深度上有同一容量，则 (1) 成立。故在有尺度律的实际切线中，**连续负洞容量对整个零场磁律单射**。这里无需它们同属某个满足 (1) 的连通族。根据[正负换算 (1)](mouth.md)也可只给连续竖直正柱并。还可只比较一个固定的非零负洞图样在任意多枚互距为正的相同小副本上的混合差分，见[分离核 (2)](boundary.md)。

## 两份正壁上的局部投影

在独立的 $X_1^+,X_2^+$ 上取零时 Hilbert 空间的张量积，真空 $\Omega=\Omega_1\otimes\Omega_2$。单份向量均视为在另一份放真空。记
$$
       D=D^{(1)}+D^{(2)},\qquad
       \lambda_i=\frac{\kappa_i}{\kappa_1+\kappa_2}.
$$
用 $D$ 的所有正欧氏时间分离点乘积和真空作闭线性包 $\mathcal V$，投影记作 $P$。对正时间某一点的单插入向量 $v_i=[D^{(i)}]$，有
$$
                         P v_i=\lambda_i(v_1+v_2).                   \tag{2}
$$
确实取与任一 $D$ 乘积的配对，反射的这枚插入位于负时间，与其余各点分离。用普通矩的分区展开。含这枚插入的块若为单点则为零，否则只余第 $i$ 份的同阶累积量，正是把它换为 $D$ 后的 $\lambda_i$ 倍。其余块完全相同。两边与真空的配对也都为零。

零时片仍记为 $\Pi=\{(x,z):z>0\}$。对支撑在同一内部闭圆盘 $K\subset\Pi$ 的任意有界乘法 $A$，可取 $\widehat A$ 满足
$$
 \begin{gathered}
      \widehat A\Omega=P A\Omega,\qquad
      \|\widehat A\|\le\|A\|,\qquad
      [\widehat A,P]=0,\\
      [\widehat A,\mathcal M_i(O')]=0
        \quad(i=1,2,\ O'\Subset\Pi\setminus K).
 \end{gathered}                                                     \tag{3}
$$
可保持自伴性和中心化。后面只用与外部小片乘法、充分小的局部更新对易，因而先核对这些。对一般 $O'$ 中的更新，以下还给出各份正规切片都局域在任一略大于 $K$ 的盘内，由[零时片 (3)](trace.md)及分离更新对易遂得所写形式。

给出 (3) 在独立积上的细节。时间、水平平移、推进及保持零时片的空间共形运动皆取两份的同步张量积，$H=H_1+H_2$。右楔代数取 $\mathcal A_{1,+}\bar\otimes\mathcal A_{2,+}$，相对真空的模群为两份推进群的积，左楔为右楔的对易代数。亦可直接核验模算子。两份 Tomita 算子的代数张量积在 $\mathcal A_{1,+}\Omega_1\odot\mathcal A_{2,+}\Omega_2$ 上作用为相应伴随，按两份模算子的独立谱截断和各自图核逼近得积算子的图核。反向用有界乘积代数强星稠密即得。

按[位移子代数](subnet.md)原证明对 $D$ 作时间涂抹。所需近似为两份各自 $A_{\epsilon,x}^{(i)}$ 的和。热夹持后，每项是单份热夹持乘另一份 $T_{2s}$，故其 (3) 的算子范数收敛和 $Cs^{-3}$ 上盖不变。用总能量截止作该稿 (4)，严格左楔的已涂抹有界乘积与两份近似都对易，故图投影的各块属于右楔。由总正能量及水平谱锥，循环子空间仍为 $\mathcal V$。它对每个同步空间共形运动和推进都约化，因两份 $D^{(i)}$ 的维数都是三，几何变换因子相同。因而该稿 (6) 给保持真空的局部楔条件期望，在真空上给 $P$。此处没有把独立和当成新的磁切线。

搬到所有包含 $K$ 的双曲半平面。两份对侧小半平面代数的乘积对真空仍循环，[内部定位 (5)](interior.md)的邻接证明给出共同的 $\widehat A$。它与每个外点附近两份的小片更新及外部片乘法对易。把另一份任一正规泛函作用于 $\widehat A$ 得到单份算子，称为正规切片。按[零时片局域判据 (4)](trace.md)，每个第 $i$ 份的切片都在任意略大开盘 $O\supset K$ 的 $\mathcal M_i(O)$ 中。这也说明沿后面的计算不必先假设关于双份代数交集的任何对偶性。

## 两个磁方向

令 $M_{i,h,y}$ 表[内部预测稿 (2)](recovery.md)中第 $i$ 份内部中心化磁窗，$y=(x,z)$ 在固定内部紧集，窗半径为 $hz$。取 $v_i(y)=[D^{(i)}(x,\tau=z)]$，写
$$
        b_i(h,y)=\langle v_i(y), M_{i,h,y}\Omega\rangle
                 =z^{-3-\Delta_i} b_i(h,(0,1)).
$$
各 $b_i$ 在该紧集上一致正且有界，见该稿 (3)。把 $M_{j,h,y}$ 截至 $\pm h^{-\Delta_j}\log(1/h)$ 再中心化，得 $A$。其真空上二次截断误差小于任意固定幂，故由 (2)、(3)
$$
             \langle v_i(y),\widehat A\Omega\rangle
                        =\lambda_i b_j(h,y)+O_N(h^N).              \tag{4}
$$
对第 $i$ 份取另一份的真空切片 $B_i$，是中心化自伴元，$\|B_i\|\le \|A\|$。左端等于 $\langle v_i(y), B_i\Omega_i\rangle$。按局域性和[内部预测 (2)](recovery.md)此量至多 $C h^{\Delta_i-\Delta_j}\log(1/h)$。若 $\Delta_i>\Delta_j$，与 (4) 矛盾。故 $\Delta_1=\Delta_2=\Delta$。

对每个 $B_i$ 再用同一预测，取时间间隙 $s>0$，允许同时测试 $v_i(y)$。由 (4) 读得该稿 (2) 的系数
$$
        \alpha_i=\lambda_i b_j(h,y)/b_i(h,y)
                          + O_s(h^\gamma\log(1/h)).
$$
取同一列 $h\downarrow0$，使 $b_i(h,(0,1))\to b_i>0$，$i=1,2$。因两维数相同，系数沿此列在紧集上一致趋向 $\lambda_i b_j/b_i$。

还须去掉同时激发两份的余项。取任意 $G_i\in\mathcal H_i$，$\omega_i$ 为真空态。在半径 $2hz$ 的盘代数上，正规泛函
$$
   \ell_i(C)=\langle T_{i,s}G_i,C\Omega_i\rangle
       -\langle T_{i,s}G_i,\Omega_i\rangle\omega_i(C)
$$
范数至多 $C_s h^\Delta\|G_i\|$，由[内部预测 (2)](recovery.md)对实虚部中心化后使用，磁窗与固定正时间测试的配对一致有界。因此
$$
      |(\ell_1\otimes\ell_2)(\widehat A)|
               \le C_s h^{2\Delta}\|G_1\|\|G_2\|\,\|\widehat A\|
               \le C_s h^\Delta \log(1/h)\|G_1\|\|G_2\| .
$$
确实先在一份用 $\ell_i$，所得算子的范数用另一份任意正规单位泛函检验。每个切片局部，故可用第一份的局部范数上盖。所得算子本身又在第二份的局部代数中，故可再用第二份的上盖。

对 $T_{1,s}G_1\otimes T_{2,s}G_2$ 展开两泛函，真空项为零，单份项按上面的 $\alpha_i$ 取代，双份项趋零。乘内部紧支光滑片测试 $f(y)$ 后对 $y$ 积分，仿[内部预测稿 (4) 后](recovery.md)用磁窗近似单位，左边取 $P M_{j,h,y}\Omega$，故不必可测选择 $\widehat A$。热转移值域的乘积稠密，得
$$
                 P M_j(f)\Omega=\sum_{i=1}^2
                      \frac{\lambda_i b_j}{b_i}\,M_i(f)\Omega .       \tag{5}
$$
其中 $M_i(f)$ 均为零时片中心化磁迹。

## 回到无壁面律

写 $C_i(f,g)$ 为各自的正壁中心化片协方差。$P$ 自伴和 (5) 给
$$
          \lambda_1 b_2^2 C_1(f,g)=\lambda_2 b_1^2 C_2(f,g).
$$
同步沿高度移到无穷，按[单份反演末段](recovery.md)得到两份无壁面协方差的同一关系。两条原切线均取轴距一规范，故两份无壁面协方差相同，且 $\lambda_i=b_i^2/(b_1^2+b_2^2)$。置
$$
                  M=b_1 M_1+b_2 M_2,\qquad N=b_2 M_1-b_1 M_2 .
$$
由 (5) 有 $M(f)\Omega\in\mathcal V$，$N(f)\Omega\perp\mathcal V$。

若各 $M$ 磁窗各支在两两正距的内部小盘，对应乘积在真空上仍属于 $\mathcal V$。确实依次对一枚 $M$ 截断成 $A_n$，用 (3) 取 $\widehat A_n$，将其与其它盘的有界谱函数对易。因 $\|\widehat A_n\|\le n$ 及 $\|(\widehat A_n-M)\Omega\|$ 比任意负幂更小，对其它乘积在绝对值 $n$ 处再截断即可，如[单份反演](recovery.md)对乘积的归纳。一般乘积由细分割去掉相邻小胞，平方误差由两份无壁 Wick 上盖、内部等价性及片二点的局部可积性控制。这给出
$$
                E[N(f_1)M(f_2)\cdots M(f_n)]=0 \qquad(n\ge2).
$$
对含唯一 $N$ 的每个子积都成立，故相应联合累积量为零。利用独立性再移到无穷，记两份无壁面累积量为 $K_{n,i}$，得到
$$
                    b_1^{n-2}K_{n,1}=b_2^{n-2}K_{n,2}
                           \qquad(n\ge2).                           \tag{6}
$$

最后用四阶的近点检验。取原点附近半径 $\delta$ 内的一枚非负光滑概率窗 $f_\delta$，另取远离它的两枚固定非负非零光滑面窗 $g,k$。以 $Z_i$ 表第 $i$ 份无壁零时片。由 t13s [偶图样融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)，有
$$
    \left|\operatorname{Cov}\big(Z_i(f_\delta)^2,Z_i(g)Z_i(k)\big)\right|
            \le C\delta^\epsilon,\qquad \epsilon>0.
$$
确实在格面上第一读数翻号偶，其一阶绝对矩为 $O(q_{\lfloor\delta R\rfloor}/q_R)$。第二读数一阶绝对矩有界，图样相对误差中的 $q_R/q_{\lfloor\delta R\rfloor}$ 正好抵消。先固定 $\delta$ 送格极限即可。因此以两份相同的无壁协方差记作 $C$，
$$
         K_{4,i}(f_\delta,f_\delta,g,k)
          = -2 C(f_\delta,g) C(f_\delta,k)+O(\delta^\epsilon).
$$
主项的绝对值有一致正下界。代入 (6) 并送 $\delta\downarrow0$，强制 $b_1=b_2$。故所有阶无壁面矩相同。指数矩决定面律，按 t13s [单面重建](../../20261211-tangent-uniqueness/fk/single.md)得到整个零场体磁律相同。[洞底稿 (3)](mouth.md)即给 $\kappa_1=\kappa_2$。

至此，[单份反演](recovery.md)所列的 C 两条件判据可去掉单位有限性和连通性论证。仍待证明全部切线各自有尺度律，以及负洞容量跨切线相同。
