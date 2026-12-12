# 固定整片预测的局部误差阶

在任一实际归一磁切线上，采用[单腿速度](velocity.md)、[中间标记 (1)–(5)](weight.md)及其候选前提。$P_s^x$ 是给出面方片 $Q_s(x)$ 记录后的条件期望，$P_U$ 指定开面的任意固定方片 $U$ 时同理。窗 $\phi$ 是任意非负光滑紧支面概率密度，$\phi_{h,x}(y)=h^{-2}\phi((y-x)/h)$。写
$$
        E_X(h,s)=\|(1-P_s^0)V(\phi_{h,0})\|_2,\qquad
        \sigma(h,s)=\sqrt{h/s}\,g(h)/g(s).
$$

## 结论

对于 $h\ll s$，
$$
           E_X(h,s)\le C_\phi\sqrt{h/s}\,g(h).                     \tag{1}
$$
如果 $X$ **没有**尺度律，则存在 $s_0>0$，使对每个固定 $0<s\le s_0$，
$$
 \boxed{\begin{split}
      &0<\liminf_{h\downarrow0}
             \|(1-P_s^0)V(\phi_{h,0})\|_1 ,\\
      &0<\liminf_{h\downarrow0}\frac{E_X(h,s)}{\sqrt h\,g(h)}
        \ \le\ \limsup_{h\downarrow0}\frac{E_X(h,s)}{\sqrt h\,g(h)}
                             <\infty .
 \end{split}}                                                      \tag{2}
$$
因 $\alpha>1/2$，分母 $\sqrt h\,g(h)$ 至少以 $h^{1/2-\alpha}$ 的量级发散。$s_0$ 可依赖切线，且二次下盖的常数可依赖 $s,X,\phi$。若已有尺度律，则由[逐槽判据 (4)](velocity.md)，$h$ 充分小时 (1) 的左边为零。

特别地，在所有实际切线上证明下列任一项即足以接 [07 排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。每条切线可单独选一枚上述 $\phi$。只须沿任一列 $s\downarrow0$，对每个这样的 $s$ 各自有趋零的 $h$ 使一次误差趋零，或使二次误差为 $o(\sqrt h\,g(h))$。这里的二次误差指二次范数。

## 一层误差

按[磁速度稿 (6)](velocity.md) 分成二幂距离 $r$ 的环带，记 $V_r$ 为该档对 $V$ 的贡献。权取 $q_{r,y}(z)=|y-z|^2\chi(|y-z|/r)$，以 $y$ 表磁端，$z$ 表应力端。具体地，
$$
        V_{r,\epsilon}(f)
         =\frac{g(\epsilon)}{\epsilon}
              \int f(y)L_{q_{r,y}}u_{A_\epsilon^y}\,d^2y
                \longrightarrow V_r(f)
                                   \quad\text{于 }L^2(\pi) .        \tag{3}
$$
这是[单环强极限](aperture.md)按固定尺度光滑两端权的线性延拓。也与 [t13v 单环 (1)](../../20261211-ising-kac-fold/generator/annulus.md) 一致。取 $\epsilon\ll r\wedge h$。

设 $\operatorname{dist}(x,U^c)\ge s$ 且 $h\ll s$。用面上固定范数计算距离，常数容许调整。有
$$
 \|(1-P_U)V_r(\phi_{h,x})\|_2
     \le C_\phi \min\{1,(r/s)^p\}
       \begin{cases}
          g(r),&r<h,\\
          \sqrt{h/r}\ g(h),&r\ge h ,
       \end{cases}
       \qquad p=1+\kappa>1 .                                       \tag{4}
$$
此外，
$$
          \|(1-P_U)V_r(\phi_{h,x})\|_1
                    \le C_\phi\,g(r)\min\{1,(r/s)^p\}.             \tag{5}
$$

先解释端点的二次平均。在 $r$ 单位下用[中间标记](weight.md)的 $W_{\epsilon,r}$。若 $|y-y'|=l\le C h\lesssim r$ 则
$$
   E[W_{\epsilon,r}(y)W_{\epsilon,r}(y')]
                      \le C (l/r)\,g(l)^2/g(r)^2 .
$$
$l\gg\epsilon$ 时用 [03 合并 (1)](../../20261211-ising-c4-03-even-channel/fusion.md) 的两枚一次标记和零次核，在 $l\asymp r$ 时直接分开近端。$l\lesssim\epsilon$ 时用标记自身的二次矩 (1) 与 $\sqrt{\epsilon}\,g(\epsilon)\lesssim\sqrt l\,g(l)$。于是由滑动上幂 $2\beta-1<1$，
$$
   \left\|\int\phi_{h,x}(y)W_{\epsilon,r}(y)\,d^2y\right\|_2
                           \le C_\phi\sqrt{h/r}\,g(h)/g(r)
                                  \quad(h\lesssim r).
$$
若 $h>r$，在每片宽 $c r$ 的小格内按上式处理后用三角不等式，共付常数。这里每格先按其最大密度和面积估计，共有 $O((h/r)^2)$ 格，每份质量上盖 $C_\phi(r/h)^2$。

在 (3) 的单点磁端把 $A_\epsilon^y$ 预测到半径 $c r$ 的半盒壁上，减去底面函数并除以近端振幅 $U_y$。按[磁标记稿 (3)–(5)](aperture.md)，$U_y\asymp b_{\epsilon,r}(y)$。将单位尺度应力片分得足够小，在近邻的两枚 $y,y'$ 上使用共同外权 $U_y U_{y'}$，详见 [t13v 单环 (4)](../../20261211-ising-kac-fold/generator/annulus.md)。这样得到的二次上盖为上述 $W$ 平均的二次范数乘 $C g(r)$，因为
$$
                \frac{g(\epsilon)}\epsilon\,r E U_y\asymp g(r).
$$
若 $r\ll s$，将半径 $s$ 外的底面填成确定记录，逼近量只读 $U$，两端改动各付 $(r/s)^p$。这是 [05 通量投影 (1)–(2)](../../20261211-ising-c4-05/energy/profile.md) 的填表计算。在包住单位尺度各小格和近端的大半盒上，改动的侧顶壁密度比为 $l/E_\xi l$，$l=1+O((r/s)^p)$，且可让 $l$ 作为壁记录的函数不读大半盒内圈底面。按[本目录挖孔计算](aperture.md#另一端远处开孔) 展开，所得三项照样用同一外权。可对邻近两端共用这份大半盒和外侧填表。恢复到条件投影时只需一个二次近似，投影误差不大于填表误差。故得 (4)。

一次范数不必付两枚端点。对固定磁端用外权 $U_y$，再作带权 Cauchy 即得 $C g(r)$，填表时同样多 $(r/s)^p$。条件预测在一次范数上至多付两倍逼近代价，这证明 (5)。上述计算在原格取有限应力格系及固定正高度起点，按 [05 外权块 (1)](../../20261211-ising-c4-05/energy/block.md) 后用守恒积分；传成已给切线上的投影时用[片迹强收敛](../../20261211-tangent-uniqueness/fk/subplane.md)。上盖对所有充分小的 $\epsilon$ 一致。

把 (4) 按 $r$ 求和，$r<h$ 时总费用至多 $C(h/s)^p g(h)$，$h\le r\le s$ 用 $p>1/2$，$r>s$ 用 $r^{-1/2}$ 的二幂尾，得到 (1)。另由 (5) 有 $\|(1-P_U)V(\phi_{h,x})\|_1\le C_\phi g(s)$。

## 不加权的一次下盖

若对每个面方片 $U$、每个紧支于 $U$ 的光滑 $f$，均有 $(1-P_U)V(f)=0$，则 [t13v 逐槽稿 (5)](../../20261211-ising-kac-fold/generator/velocity.md) 及 [03 单腿压缩 (5)](../../20261211-ising-c4-03-even-channel/plane/strong.md) 给尺度律。其证明只需对单一非负光滑概率窗的全部小倍率有局部可测性。因而无尺度律时可固定 $U$ 与实光滑 $f$，使 $(1-P_U)V(f)\ne0$，且 $\operatorname{supp} f$ 距 $U^c$ 有正间距 $s_0$。选有界实面测试 $H$ 满足
$$
                      P_U H=0,\qquad
                      E[H V(f)]=c_*>0 .
$$
例如对该非零残差截幅再减去条件均值。对每个 $s\le s_0$，由平移及塔式性质，
$$
 \left|E\left[H\int f(x)V(\phi_{h,x})\,d^2x\right]\right|
          \le \|H\|_\infty\|f\|_1
                       \|(1-P_s^0)V(\phi_{h,0})\|_1.
$$
左边趋于 $c_*$，因为磁窗卷积在光滑拓扑中收敛。这证明 (2) 首行。

## 给近端加权的恒等极限

记 $T_{h,d}$ 和 $\Lambda_{h,d}$ 如[中间标记 (1)–(2)](weight.md)，$0<h\ll d\ll s\wedge1$。设
$$
                   R_{h,d}(x)=T_{h,d}(x)/\Lambda_{h,d}.
$$
它只读 $Q_d(x)$，有 $\|R_{h,d}(x)\|_2\lesssim1/\sigma(h,d)$。下面证明
$$
 \boxed{\quad
       \lim_{d\downarrow0}\limsup_{h\downarrow0}
        \left| E\left[H\int f(x)R_{h,d}(x)
                                V(\phi_{h,x})\,d^2x\right]-c_*\right|=0 .
       \quad}                                                       \tag{6}
$$
这里 $R$ 自身的一次范数趋零。若从 $R$ 的单独弱极限计算 (6)，会漏掉整个常数。

先固定一档 $r$。对 $V_r$ 作 (3) 的替换，固定 $h,d$ 送 $\epsilon\downarrow0$。每个 $R$ 此时有确定上界。以固定正高度 $t$ 的 $-\Gamma_\xi(A_\epsilon^y,T(q_{r,y},t))$ 代替 $L_{q_{r,y}}u_{A_\epsilon^y}$。对所求期望的误差为
$$
                     O_{r,f,H}((t/r)^\kappa)
$$
且对 $h\ll d\ll r$ 一致。实际上固定 $x,y$ 有 $|x-y|\le C_\phi h$，在上述单端估计中改用外权 $R_{h,d}(x)U_y$。这份权只读离应力小格正距的近底面。按[中间标记 (3)](weight.md)，$E[R_{h,d}(x)U_y]\le C E U_y$。守恒积分到高度 $t$ 即得所写误差。原格先允许任意非负有界局部面权，再由柱函数逼近和片迹收敛使用实际的 $R$；固定 $h,d$ 的上界可依赖这两个参数，最后的估计只含已归一的权均值。

固定 $r,t>0$ 后，按[磁标记稿 (6)](aperture.md) 及权的光滑位置平均，所求项在 $\epsilon\downarrow0$ 后变为
$$
   -a_1 E\left[ H\int
        \left(\int f(x) \phi_{h,x}(y) R_{h,d}(x)\,d^2x\right)
                       D_y(T(q_{r,y},t))\,N_1(dy)\right].
$$
内括号中 $f(x)$ 可换成 $f(y)$，费用为 $O_{r,t,H,f}(h)$，由 $\bar T N_1/\Lambda_{h,d}$ 的统一一阶质量。应力梯度有确定的局部上界和连续模，按 [03 曲线稿 (2)](../../20261211-ising-c4-03-even-channel/curve.md) 和 [05 单梯度 (2)](../../20261211-ising-c4-05/energy/rank.md)；当 $y$ 同时移动 $q_{r,y}$ 时，可把应力支撑放入固定的有限壳系，在各壳使用随 $y$ 光滑变化的有界系数。于是[中间标记 (2)](weight.md) 的弱收敛使上式趋于
$$
              -a_1 E\left[H\int f(y) D_y(T(q_{r,y},t))N_1(dy)\right].
$$
再送 $t\downarrow0$ 得 $E[H V_r(f)]$。特别是每个固定档在 (6) 的两层极限都已核对。

最后核对可和性，这一步需要 $P_U H=0$。若 $r>Kd$，用同一份外权 $R_{h,d}(x)U_y$，$K$ 取充分大，按 (5) 的证明有
$$
     E\!\left[R_{h,d}(x)\left|(1-P_U)V_r(\phi_{h,x})\right|\right]
          \le C_\phi g(r)\min\{1,(r/s)^p\} .                        \tag{7}
$$
这里条件化后因 $R_{h,d}(x)$ 为 $U$ 可测仍只付两倍。若使用 $r$ 单位，$E[R_{h,d}(x)W_{\epsilon,r}(y)]$ 的统一上盖正是[中间标记 (3)](weight.md) 取 $t=r$，允许 $r>1$。所以 (7) 对大、小两头均按二幂可和。若 $r\le Kd$，用二次 Cauchy、(4) 以及 $\|R_{h,d}\|_2\lesssim1/\sigma(h,d)$，得这些档的总费用至多
$$
  C_{s,K}\frac{h^p g(h)+\sqrt h\,g(h)\,d^{p-1/2}}
                    {\sigma(h,d)}
                   \le C_{s,K} d^p g(d)=o(1).
$$
这里 $h\ll d$。于是 (6) 由有限档逼近及 (7) 的一致可和尾得证。对 $H$ 没有磁多项式或额外局部性的要求。

## 二次下盖

先在 (6) 中固定充分小的 $d$，使内期望在所有充分小 $h$ 上大于 $c_*/2$。由 $R_{h,d}(x)$ 的支撑，可在 $x$ 处将 $V(\phi_{h,x})$ 减去 $P_s^x V(\phi_{h,x})$ 而不改变期望，故
$$
           c_*/2\le C\|H\|_\infty\|f\|_1
                                  E_X(h,s)/\sigma(h,d).
$$
这证明 (2) 第二行。固定 $d$ 对 $h$ 独立是本步必要的次序。

归结到尺度律时，已知的法向速度估计本身只给 (1)。要完成选择仍需在原模型使 (1) 的一个上盖严格改善，或用其它信息排除 (6) 右侧严格正。
