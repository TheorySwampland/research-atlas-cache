# 指定换色的关键站和整层重采样

沿用 t17z [二元表 (1)][bit]、[类型格条件 (1)–(3)][type] 的符号。在**外腿全取零色的记录律**上测试任意指定的非齐次改色。该区别使下面的不等式可用。物理输入是题定三维临界最近邻铁磁原格、零场、无限体积自由态和[滑动磁幂][base]等候选。令 $q_r=g_r^2=\langle\sigma_0\sigma_{[r]e_1}\rangle$，固定
$$
      1/2<\alpha\le b<3/4,\qquad
 c(s/r)^b\le g_r/g_s\le C(s/r)^\alpha\quad(1\le s\le r).
$$
下文先用对称自由有限盒，固定物理位置送盒宽到无穷。涉及重数、类型及解表的误差界一律允许取耗尽上极限，无需给无限图指定无穷远边界条件。

## 1　有限图上的影响不等式

折到 $x_1,x_2\ge0$，置
$$
 Z_{ab}(x)=\tfrac14(-1)^{ab}\sum_{\mu,\nu=\pm1}
             \mu^a\nu^b \sigma_{(\mu x_1,\nu x_2,x_3)} .
$$
取固定偶数 $d$ 条外腿，位置可重，$S=\prod_{j=1}^d Z_{00}(x_j)$，$Z_\lambda$ 为同一位置表按 $\lambda\in(\mathbb F_2^2)^d$ 指定颜色的乘积。设 $\langle S\rangle>0$。记 $\mathbb P$ 为以零色求和归一的无色记录律，$m$ 为全部边重数，$I_u$ 为开象限站的异或型指示，$J_u=1-2I_u$。写 $\nu_m=\mathbb P(I\in\cdot\mid m)$。$A_\lambda$ 表该记录的两张线性表均容许 $\lambda$，作为指示函数使用。$\mathcal L$ 为所有可行外腿着色的集合。

对任意确定的有限开象限站集 $D$，令 $\mathcal J_u$ 是原格四枚镜像自旋的乘积，$J_D,\mathcal J_D$ 表分别对 $D$ 取乘积。则
$$
 \mathbb E A_\lambda J_D
    =\frac{\langle Z_\lambda\mathcal J_D\rangle}{\langle S\rangle},
 \qquad j_D(m)=E_{\nu_m}J_D\ge0,\qquad
 \left|\mathbb E A_\lambda J_D\right|\le
           \mathbb E j_D(m)=\frac{\langle S\mathcal J_D\rangle}{\langle S\rangle}.
                                                               \tag{1}
$$
首式在每个站先按纯色或等幅分开，$\mathcal J$ 分别为 $+1,-1$。可解时内部解数和零色相同。第二式按[类型稿 (2)][type]，在固定 $m$ 下把边轨道内自旋积的平均升至相应重数次方，乘零色外腿与 $\mathcal J_D$，回到原自旋展开时系数全非负。最后的不等式是把 $Z_\lambda$ 展回原自旋后逐项取绝对值，使用零场 GKS。这些论证允许任意固定外腿表。条件于非零色成功后 $J_D$ 的均值不要求非负。

$A=A_\lambda$ 随异或站集合递增。固定 $m$ 的 $\nu_m$ 满足格条件，因为相等约束在偶度时蕴含异或约束，齐次解空间维数超模，见[类型稿 (1)][type]。结合 (1)，得到
$$
 \boxed{\quad
  0\le E_m\operatorname{Cov}_{\nu_m}(A,I_u)
    =\tfrac12 E_m[(E_{\nu_m}A) j_{\{u\}}(m)]
                      -\tfrac12\mathbb E A J_u
    \ \le\ \frac{\langle S\mathcal J_u\rangle}{\langle S\rangle}.
       \quad}                                                    \tag{2}
$$
关键在第一项。它包含依重数变化的一整个仿射问题，但乘上的是非负的齐次四自旋均值，故可以扔掉条件成功概率。若只用 $J_u$ 的通常二次范数，这一步没有任何距离增益。

## 2　同时适用于观测和擦除

取确定站集 $\Gamma$，记
$$
        B(\Gamma)=\sum_{u\in\Gamma}
                       \langle S\mathcal J_u\rangle/\langle S\rangle .
$$
有以下两个不同方向的结论。
$$
 \boxed{\begin{aligned}
 E_m\,d_{\rm TV}\big(\mathop{\rm law}(\mathcal L,I_\Gamma\mid m),\
      \mathop{\rm law}(\mathcal L\mid m)\otimes
                      \mathop{\rm law}(I_\Gamma\mid m)\big)
      &\le C_d B(\Gamma),\\
 \Pr\{\mathcal L(m,I)\ne\mathcal L(m,I')\}
      &\le C_d B(\Gamma).
 \end{aligned}}                                                    \tag{3}
$$
首行比较给定重数后的联合律及边际乘积。次行给定 $m,I_{\Gamma^c}$，将 $\Gamma$ 上全部类型按原条件律重新抽取，允许新旧样本任意耦合。固定 $m$ 不等于只给出 $\Gamma$ 邻近的重数。特别地，存在只读 $m,I_{\Gamma^c}$ 的同一张预测表，整表错误概率至多 $C_d B(\Gamma)$。

设 $G$ 是 $I_\Gamma$ 上任意取值于 $[0,1]$ 的函数，$H$ 是整表任意事件的指示。$U=\sum_{u\in\Gamma} I_u$、$V=\sum_\lambda A_\lambda$ 满足 $U\pm G,V\pm H$ 都递增。对同号、异号分别用正关联后相加即得
$$
                      |\operatorname{Cov}(G,H)|\le\operatorname{Cov}(U,V).
$$
逐个可能的表求和并用 (2) 即给首行，只在 $d$ 上付有限常数，未对 $2^{|\Gamma|}$ 个图样求和。

再给定 $m,I_{\Gamma^c}$，把同一不等式用于 $G=H=A_\lambda$，$V$ 只取 $A_\lambda$，得
$$
 \operatorname{Var}(A_\lambda\mid m,I_{\Gamma^c})
      \le\sum_{u\in\Gamma}\operatorname{Cov}(A_\lambda,I_u\mid m,I_{\Gamma^c}).
$$
对外部类型积分后每项至多 $\operatorname{Cov}_{\nu_m}(A_\lambda,I_u)$，因为两条件均值随外部类型递增。任意两份同边际零一变量不等的概率至多方差的四倍。对有限张表位求和证次行。给定保留资料取条件概率最高的整表，错误率不大于再独立抽取，得预测断言。

## 3　被改变的正是指定外腿能否通过

称 $u$ 关键，如果保持 $m$ 和其它所有类型，只改 $I_u$ 能改变 $\mathcal L$。此定义允许事后选要改的颜色。令 $d_u$ 为含外腿的度。齐次约束给
$$
 \Pr(I_u=a\mid m,I_{\ne u})\ge c\,2^{-C d_u}\qquad(a=0,1)
$$
因为当地先验比及解数之比均在该指数范围。故对给定 $A_\lambda$，在 $u$ 对它关键时，上述单站条件协方差至少 $c\,2^{-C d_u}$。由全协方差和 (2)，对每个 $\epsilon>0$，
$$
 \Pr\{u\text{ 关键}\}
       \le C_{d,\epsilon}
          \big(\langle S\mathcal J_u\rangle/\langle S\rangle\big)^{1-\epsilon}.
                                                               \tag{4}
$$
(4) 限下节分离情形。此处用 $E e^{t d_u}\le C_{t,d}$，任意固定 $t>0$。把邻接轨道的键乘 $e^t$ 就给生成函数。$S$ 本身可变号，须控制带旧腿的比。展开有限键改权为正系数单项式，每项与 $S$ 的配对至多 $C_d\langle S\rangle$，理由同下节的局部壳估计。因而只在这些分离位置使用上述一致指数矩。再用 Hölder 即得 (4)。不需要假定非齐次成功条件律也满足格条件。

## 4　严格低于一维的计数

取尺度 $R$，全部外腿在半径 $C R$ 内。令 $\Gamma$ 的站及其镜像距两张镜和每个外腿的每个像至少 $cR$，且都在半径 $C R$ 内，$c,C$ 固定。允许外腿之间距离远小于 $R$。则
$$
             \langle S\mathcal J_u\rangle/\langle S\rangle
                                  \le C_{c,C} q_R^2 .               \tag{5}
$$
事实上固定每条腿的物理像后，乘积本身可变号，故不能直接以条件上界支付相对误差。可在 Wick 的单根消去不等式中只消掉四枚新磁点。该不等式为
$$
       \langle\sigma_x\sigma_B\rangle
               \le\sum_{y\in B}\langle\sigma_x\sigma_y\rangle
                                        \langle\sigma_{B\setminus y}\rangle .
$$
有限图上由双流换源，含 $x$ 的分量必含另一外标，求并上界即得，重标按带标号的槽处理。每次付 $C q_R$。若删去 $2j$ 条旧腿，则原有旧腿矩由 GKS 至少是剩余矩乘 $c_d q_R^j$，将删去的旧腿任意配对即可。一共要消 $2+j$ 对，故仍付 $C_d q_R^2$。对旧腿像平均得 (5)。若另加任意固定个在 $u$ 邻域的自旋，消去时局部配对只用一，跨向旧腿的配对共 $2j$ 次，付 $C_d q_R^{2j}$，足以补回。这也给 (4) 所用的指数矩。上述二点上下盖在固定 $R$ 先取足够大盒，或按耗尽读。

因此对 $|\Gamma|\lesssim R^3$，关键站数期望至多
$$
      C_\epsilon R^{3-4\alpha+\epsilon}.
                                                               \tag{6}
$$
指数可取严格小于一。整份体积里绝大多数平行横截面上，任一站单独改动都无法改变任何外腿着色的成败。对任意预选的 $O(R^{2+\delta})$ 站，只要 $\delta<4\alpha-2$，(3) 同时给整片重采样的严格幂小量。这是两种不同的稳定性。若再给定一项非齐次成功，只需将失败概率除以该事件的概率。

还有一种几何结论。取满足上述分离的体盒 $D_R$。将关键站缩放到单位盒。对任意坐标轴，全部投影点所占的单位格段总长期望趋零。甚至按任意固定 $a>3-4\alpha$，用边长 $R^{-1}$ 的立方覆盖它们，$a$ 次直径和的期望也趋零。这只在格分辨率上断言，不是对任意 Hausdorff 极限集的维数上盖。尤其不能推断一个可行改变量的支撑不连通。

[bit]: ../../20261212-ising-trace-ward/bit.md
[type]: ../../20261212-ising-trace-ward/type.md
[base]: ../../20261211-tangent-uniqueness/fk/screen.md
