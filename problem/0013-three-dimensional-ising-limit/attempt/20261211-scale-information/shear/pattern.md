# 第二层任意正周期图样在相对伸缩下的极限

ising-04，Lacia。接 [周期源 (1)–(3)](cell.md) 与 [全频二次上盖](../band/grid.md)。沿用其候选前提、[双层积分](../relative/continuity.md)及[形状压强](../band/shape.md)。本页保留第二层上的整个周期图样。它在极限中通常不能以自身平均值替代。

## 结论

任取两份实际三维临界磁切线 $X,Y$，单位各自固定为任意正数倍。先独立。令 $a$ 为连续、严格正的 $\mathcal L$ 周期函数。$D$ 是体积倍率一的实可逆矩阵。记
$$
 \begin{aligned}
    \Pi_D(t,a)&=\lim_{B\uparrow\mathbb R^3}
        |B|^{-1}\log E\exp\left\{t\int_B X(x) a(Dx) Y(Dx)\,dx\right\},
                    \qquad t>0,\\
    P_a(s)&=\lim_{V\uparrow\mathbb R^3}
        |V|^{-1}\log E\exp\{s Y(a\mathbf1_V)\}.
 \end{aligned}
$$
以下只需 $D$ 取正对角矩阵，或在左右各乘固定的正交矩阵，物理长方体可沿右奇异向量取向。对序列 $D_n$ 要求
$$
           |D_n^{\mathsf T}k|\longrightarrow\infty
            \quad\text{对每个 }0\ne k\in\mathcal L^*,
            \qquad
   \mathcal L^*=\{k:\ k\cdot x\in2\pi\mathbb Z\ (x\in\mathcal L)\}.
                                                                    \tag{1}
$$
例如取 $D_n=\operatorname{diag}(T,T,T^{-2})$，$T\to\infty$，只须没有非零周期频率平行第三轴。先固定 $D_n$ 取热力学极限，则
$$
 \boxed{\quad
       \lim_n \Pi_{D_n}(t,a)
              =\sup_{m\ge0}\{P_a(tm)-I_X(m)\}=:L_{XY}(t,a).
       \quad}                                                       \tag{2}
$$
$I_X$ 是第一层恒场压强 $F_X$ 的凸共轭。式 (1) 也允许只有第一轴趋于无穷且其余两轴中一条固定，只需格子满足相应的不共振条件。结论不预先假设任何伸缩律。

## 正的标量解

写 $N(s)=P'_a(s)$，均值密度 $m_s(y)$ 取[周期稿 (1)](cell.md)的版本。存在唯一正解
$$
                 m=F'_X(h),\quad s=tm,\qquad h=t N(s),
                                                                    \tag{3}
$$
且 (2) 右边在此处达到，并有
$$
                        L_{XY}(t,a)=F_X(h)+P_a(s)-h m .
$$
确实 $F'_X(u)/u$ 与 $N(u)/u$ 在正半轴严格递减，从无穷到零。前者用 [恒场极大点](../band/well.md)，后者用[周期稿 (1)](cell.md)。因此 $F'_X(tN(tm))/m$ 亦如此，给出唯一解。$F'_X$ 取遍 $(0,\infty)$，见[实际单层尺度 (1)–(2)](../band/native.md)，因 $n_X(r)\asymp g_X(r)$ 从无穷到零。正轴解析和严格递增也由该稿与[单层压强](../band/scalar.md)得到。对 $m>0$，$(P_a(tm)-I_X(m))'$ 与 $F'_X(tN(tm))-m$ 同号，故得到最大点及所列值。$m$ 对 $t$ 和正锥内部的有限周期扰动局部实解析，因 $F_X''(h)<m/h$，$N'(s)<N(s)/s$，所以反馈导数 $t^2 F_X''(h)N'(s)<1$。

## 每份有限形状的极限与下盖

物理作用先在固定盒作分片。正有界权下的配分及指数矩传递由无权作用的常数倍上盖和 GKS，亦可直接用磁矩的配对上盖与无权指数矩。对数配分对物理域超可加，在 $D^{-1}\mathcal L$ 平移下不变。因此每个 $D$ 的热力学极限按[周期铺砌](cell.md#周期体积)存在。常数倍上盖在 $D$ 变化时仍一致，用[固定体积的相似形状上盖](../band/shape.md)。

在物理 $B$ 和第二层 $DB$ 内分别加 $h$ 与 $s a$，取独立的两个改权作为 Gibbs 变分试验。第一份均值在体积平均下趋常数 $m$，第二份收敛至周期密度 $m_s$，两份各自有界。作用期望除体积趋 $tmN(s)=hm$，单层熵分别趋 $hm-F_X(h)$ 和 $sN(s)-P_a(s)$。因而对所有 $D$ 有 $\Pi_D(t,a)\ge L_{XY}(t,a)$。

## 非常数乘子的高频平均

在第一层用恒源 $h$ 的全频上盖，记其物理卷积算子为 $\mathcal C_X$，连续或有界可测乘子 $G_X$ 满足
$$
       0\le G_X(q)\le m/h,\qquad G_X\in L^2,\qquad
                      \sup_{|q|\ge A} G_X(q)\to0.
$$
记 $M_b$ 为按 $b$ 乘。对任意固定连续周期函数 $b$，由 (1)，
$$
   \left\|\mathcal C_X^{1/2}
       M_{b(D_n\cdot)-\langle b\rangle_{\mathcal L}}
                        \mathcal C_X^{1/2}\right\|_{\rm op}\to0 .     \tag{4}
$$
先一致逼近为三角多项式。对各非恒频 $k$，Fourier 侧移动 $D_n^{\mathsf T} k$，两侧频率必有一枚模至少为移距的一半，另一枚只需全局上盖。余项以一致范数控制。这只要求逐频发散，没有采用共同的丢番图常数。

第二层按 [周期稿 (3)](cell.md#同时取得高频衰减) 在 $DB$ 上取 $\mathcal C_Y$，其中点乘上盖是 $(1-\eta)^{-1}m_s/(s a)$。在物理 $B$ 上记第二层拉回的算子为 $\mathcal C_{Y,D}$，第一层的压缩为 $\mathcal C_{X,B}$。令
$$
      L_B=t^2\mathcal C_{X,B}^{1/2} M_{a(D\cdot)}
                     \mathcal C_{Y,D} M_{a(D\cdot)}\mathcal C_{X,B}^{1/2}.
$$
据点乘上盖，
$$
             \limsup_n\sup_B \|L_B\|_{\rm op}\le (1-\eta)^{-1}.
                                                                    \tag{5}
$$
事实上取 $b=t^2 a m_s/s$，胞平均为 $h/m$。压缩算子的相应范数等于
$\|M_{\sqrt{b(D\cdot)}}\mathcal C_{X,B}M_{\sqrt{b(D\cdot)}}\|_{\rm op}$，
不超过全空间的对应范数。交换平方根的位置，应用 (4)，得上盖 $(h/m)(m/h)+o(1)$，即 (5)。有限投影时先固定 $B,D$，在两端频率算子的 Hilbert–Schmidt 压缩下作分片，乘积算子按迹范数收敛，故只须在充分细的分片上使用留有余量的范数界。

## 每体积迹趋零

第二层另一上盖是 $\eta^{-1}$ 乘[全频稿](../band/grid.md)在固定恒源处的二次算子，乘子记 $G_Y$。两层的 $G$ 都二次可积。在求迹时直接使用该上盖，得到
$$
            \boxed{\qquad
         \limsup_n\limsup_B |B|^{-1}\operatorname{Tr} L_B=0 .
              \qquad}                                              \tag{6}
$$
具体地，第一步除固定 $t^2/\eta$ 外，上极限至多为
$$
       \sum_{k\in\mathcal L^*}|\widehat a_k|^2
              \int G_X(q)\,G_Y(D^{-\mathsf T}q-k)\,dq_* ,
                   \qquad
      \widehat a_k=\langle a(y)e^{-\mathrm i k\cdot y}\rangle_{\mathcal L}.
$$
这是将两个卷积核按差位移相乘，对 $a(Dx)a(D(x+u))$ 取周期平均。两核乘积绝对可积，频率和绝对收敛，因两个乘子在各自的 $L^2$ 中且体积倍率一。每个固定 $k$ 上的积分趋零。先用两个紧支有界乘子作 $L^2$ 逼近，误差由 Cauchy 一致控制。最大奇异值趋无穷且行列式绝对值为一，故最小奇异值趋零。于是第二份支撑限在宽度趋零的一条带中，和第一份固定紧支相交的体积趋零。由逐项支配得 (6)。

## 留余量再逼近原剂量

固定 $0<\lambda<1$，先取 $0<\eta<1-\lambda^2$。在 $\lambda t$ 的双层配分上，用第一层的恒场二次上盖和第二层的 (3) 混合上盖。与[两次积分 (2)–(4)](../band/envelope.md)相同，行列式费用为
$\frac12\operatorname{Tr}[-\log(I-\lambda^2 L_B)]$。由 (5) 对充分大的 $n$ 它至多为 $C_{\lambda,\eta}\operatorname{Tr}L_B$。由 (6)，在规定次序下每体积的这部分趋零。因而
$$
   \limsup_n \Pi_{D_n}(\lambda t,a)
        \le F_X(h)-hm/2+
                  (1-\eta)(P_a(s)-sN(s)/2)+\eta K .
$$
这里 $K$ 是第二层高频上盖所取固定常源的常数。固定 $\lambda$ 先送 $\eta\downarrow0$，再送 $\lambda\uparrow1$。正剂量的压强斜率由两倍剂量上盖和凸性一致控制。因为 $hm=sN(s)$，这给 (2) 的上盖。
