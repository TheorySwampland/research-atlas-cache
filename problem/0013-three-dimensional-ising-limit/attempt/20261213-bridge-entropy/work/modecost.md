# 固定真空上的四阶角投影，正收缩与应力迹

## 1　只用同一真空的四条磁腿

取题定原格的任一实际切线 $X$，$G_X(1)=1$，简写 $G=G_X$，$W=\widehat G$。采用[短弦 (6)](bisector.md)的无条件部分、[固定应力单位及连续性](area-loss.md)、[角投影第 2 节](pwave.md)、[临界反演](criticalfredholm.md)及[原格选择 (6)](flowdirection.md)的候选输入。写 $T$ 为应力，$\Theta=\operatorname{tr}T$，$S=T-I\Theta/3$。固定应力单位使 $\partial_i S_{ij}=-\partial_j\Theta/3$ 在分离点成立，重复指标求和。采用上述固定端和零迹判据，即固定时分离迹消失，非固定时 $b_X(r)=\langle\Theta(0)\Theta(r e_1)\rangle$ 不恒零。以下均为纸面候选。

取非负光滑紧支体源 $h$，光滑紧支截断 $\chi$ 离源有正距离。可要求 $h$ 任意弱。定义同一真空的
$$
 \begin{split}
   C_h(x,y)&=-\kappa_4(X(x),X(y),X(h),X(h)),\\
   U_j(c,r)&=\sum_i\partial_{c_i}\int_{\mathbb S^2}
        (n_i n_j-\delta_{ij}/3)\,C_h(c+rn/2,c-rn/2)\,d\sigma(n),\\
   A_j(x,y)&=\chi(x)\chi(y)\xi(|x-y|)\,
                    U_j((x+y)/2,|x-y|).
 \end{split}                                                       \tag{1}
$$
$d\sigma$ 为概率面积。径向光滑截断 $\xi$ 在 $[0,s_0]$ 等于一，在 $[2s_0,\infty)$ 为零，$s_0$ 充分小使转动后仍在源外。共同平移微分可把两枚 $h$ 中的一枚换成 $-\partial_i h$，再乘二，故 (1) 不要求微分格自旋。核 $C_h$ 也等于真空 Hessian 对剂量的负二阶导数，按[临界反演](criticalfredholm.md)的 Legendre 公式，将真空有效作用四阶导数的每条腿放入协方差像就得到 $C_h$。

归一协方差时用**同一**真空方差作度量，
$$
        D_j=W(D)^{-1/2} A_j W(D)^{-1/2}
$$
作用在全空间 $L^2$，$W(D)$ 表 Fourier 乘子。引入一族正算子，以其 Fourier 乘子给出
$$
     \boxed{\quad
       B_\varepsilon(k)=W(k)\int_\varepsilon^{s_0}
           \frac{1-\operatorname{sinc}(s|k|)}{s^3 G(s)}\frac{ds}s ,
       \qquad 0<\varepsilon<s_0 .\quad}                             \tag{2}
$$
其中 $\operatorname{sinc}(v)=\sin(v)/v$。$B_\varepsilon$ 在 $\varepsilon$ 下降时单调增加，$0\preceq B_\varepsilon\preceq C I$，固定倍数下可作正收缩。

记 $H_h(c)=\langle\Theta(c)X(h)^2\rangle$，$\gamma_X(s)$ 取[短弦 (6)](bisector.md)的实际系数，$|\gamma_X(s)|\asymp s^3$。有
$$
 \boxed{\begin{aligned}
   s_n(D_j)&\lesssim n^{-1},\\
   \operatorname{Tr}\big(B_\varepsilon^{1/2}D_j B_\varepsilon^{1/2}\big)
      &=-\frac{2}{45}\left(\int_\varepsilon^{s_0}
                      \frac{\gamma_X(s)}{s^3}\frac{ds}s\right)
                    \int \chi^2\,\partial_j H_h\,dx+O(1) .
 \end{aligned}}                                                     \tag{3}
$$
第一行用奇异值。第二行按所写夹心取迹，每个正 $\varepsilon$ 都是迹类，余项在零端收敛。$\gamma_X$ 在所有正半径同号。因此第二行对数项不会自行振荡抵消。更精确地，

* 若 $X$ 固定，则对全部上述测试，$s_n(D_j)\le C n^{-1-\eta}$，某个 $\eta>0$。
* 若 $X$ 非固定，则存在这样的 $h,\chi,j$，使 $\int\chi^2\partial_j H_h\ne0$，(3) 后式的模按 $\log(1/\varepsilon)$ 双边增长，且 $s_n(D_j)\asymp n^{-1}$。

奇异值估计另见[谱稿](modecostrank.md)。这样，在 (1) 的**单真空四阶**实验中，$3/2$ 阶 Schatten 上盖总成立，准确门槛改为迹类。要得 C，只需对每个实际切线和上述每个测试，证明 (3) 的单个有号迹的模沿某列为 $o(\log(1/\varepsilon))$。此处不需存在移动遍历概率或简单中心。依据是若 C 失败，则有一枚非固定实际切线，见[原格选择第 7 节](flowdirection.md)。尚未证明这个次对数上盖。

## 2　近对只留下迹梯度

记 $\lambda_X(r)=G(r)\gamma_X(r)$，$M_{ab}(c)=\langle S_{ab}(c)X(h)^2\rangle$。在离源正距的紧区，
$$
      U_j(c,r)=\frac{2}{45}\lambda_X(r)\,\partial_j H_h(c)
                       +O(r^{3+\delta}G(r))+O(r^2) .                \tag{4}
$$
两枚磁点在归一近对中减去球平均，由[角投影 (4)](pwave.md)的远离接触部分得
$\gamma_X(r)n^\top S(c)n+O(r^{3+\delta})$。也可直接用[短弦 (6)](bisector.md)，先对含 $n$ 的正交架消去架内平均，再对架积分。后三个正交轴的 $n_i n_j-\delta_{ij}/3$ 相加恰为零。与 $X(h)^2$ 配对，乘回 $G(r)$。从普通四点换到负四阶累积量，真空项没有角分量，交叉乘积是光滑核，角积分从二次起。由球面四次矩公式，
$$
      \int (n_i n_j-\delta_{ij}/3)n^\top M n\,d\sigma(n)
                                   =\frac2{15} M_{ij}.
$$
负号再乘分离守恒的 $-1/3$ 给出 (4)。共同平移导数都能转到远窗，故不会损失幂。$O(r^2)$ 相对 $\lambda_X(r)$ 至少省 $2\alpha-1>0$ 次幂。于是 $U_j(c,0)=0$ 连续。

系数的符号可以不用作物理约定。说明其不随半径变号。按[短弦稿第 2 节](bisector.md)的变缓冲版本，把两方向之差与相距 $L$ 的无迹应力分量配对，除以对应的两份应力配对，误差在 $r$ 的任意正紧段上随 $L\to\infty$ 一致消失。可把应力取作 $S_{11}-S_{22}$，点差沿第三轴，分母绝对值有 $cL^{-6}$ 下盖，由固定定标、非零剪切及正时间严格反射配对。也可先将应力范数的下盖用旋转转到这分量，再按反射及实际切线紧性取得单位距下盖。差商微分用磁点预测在互离壁上作，两个磁点相距 $r$ 时在位移 $O(r)$ 的小片上，固定阶缩放导数仍有 $C G(r)$ 的近端上盖。特别这个逼近给 $\gamma_X$ 连续，且从不为零。谱稿给进一步的平滑性细节。

## 3　正夹心的迹公式

对 $a=1/|k|$，$W(k)\lesssim a^3G(a)$。在 (2) 中把正积分放大到 $(0,\infty)$，$s<a$ 段按 $1-\operatorname{sinc}(s|k|)\lesssim(s/a)^2$ 得上盖
$$
     C\int_0^a (s/a)^{2\alpha-1}\frac{ds}s .
$$
$s>a$ 段得 $C\int_a^\infty(a/s)^{3-2\beta}\,ds/s$。两者都有限，严格的磁下指数 $\alpha>1/2$ 用在第一段。

设 $P_s$ 为按半径 $s$ 球面平均平移，Fourier 乘子为 $\operatorname{sinc}(s|k|)$。置 $Q_\varepsilon=B_\varepsilon/W$ 作为乘子。每个固定 $\varepsilon$ 它是有界非负算子。核 $A_j$ 为迹类，理由是近对大小 $O(r^{3-2\beta})$ 且任意固定阶 $l$ 导数付 $r^{-l}$，用[谱稿](modecostrank.md)的 Fourier 小块迹范数求和，亦可用[周期稿第 3 节](modeordercycle.md)的分片 Taylor 逼近。因此
$$
 \begin{split}
   \operatorname{Tr}(B_\varepsilon^{1/2}D_jB_\varepsilon^{1/2})
     &=\operatorname{Tr}(Q_\varepsilon^{1/2} A_j Q_\varepsilon^{1/2})\\
     &=\int_\varepsilon^{s_0}
           \operatorname{Tr}(A_j(I-P_s))\,\frac{ds}{s^4 G(s)} .
 \end{split}                                                       \tag{5}
$$
第一行先在离零紧频带取配对，用乘子约去再稠密延拓。第二行按有限迹范数积分。$A_j$ 及 $A_jP_s$ 的核均连续紧支，迹可用越来越细的方块平均投影给出。特别前者对角为零，后者的对角积分为
$$
        \int U_j(c,s)
          \left[\int\chi(c+sn/2)\chi(c-sn/2)d\sigma(n)\right]dc .
$$
括号为 $\chi(c)^2+O(s^2)$。用 (4) 代回 (5) 得 (3)。注意 $C_h$ 为正半定也不保证 $D_j$ 有单侧矩阵序，正性只用于截止 $B_\varepsilon$。等价地，(5) 每个半径已经给出一份单独的带号壳迹。

## 4　两枚外磁腿已经够用

假设对一个 $X$，全部源外 $c$ 和全部 $h$ 都有 $\nabla H_h(c)=0$。按非负窗极化并收点，得
$$
             \langle\nabla\Theta(c)X(y)X(z)\rangle=0
$$
在三点互离时成立。将 $y,z$ 作两条等长正交短弦之差，除以相应 $G(r)\gamma_X(r)$，在 $c$ 处与 $\nabla\Theta$ 配对。用外预测误差，或先在 $c$ 上按分布微分，再用分离光滑性，得到
$$
              \langle\nabla\Theta(c) S_{ab}(w)\rangle=0
                           \qquad(c\ne w).
$$
对 $w$ 作散度，由守恒得到 $\langle\partial_i\Theta(c)\partial_j\Theta(w)\rangle=0$。故 $b_X$ 在原点外 Hessian 恒零，远端衰减迫使 $b_X\equiv0$。这与非固定判据矛盾。反之固定时由零迹输入 $\partial_j H_h\equiv0$。非固定时可把 $\chi$ 支撑限于检出的同一小球，保留积分非零，$h$ 减弱只乘剂量平方。

于是单真空实验只需外源二次系数。本文用到的角平均、共同平移微分、变半径的正收缩都没有对未知的伸缩轨道求导。
