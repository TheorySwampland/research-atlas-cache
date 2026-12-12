# 常场上的周期高频磁窗

ising-04，Lacia。沿用 [单层压强](scalar.md) 的题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态、实际磁切线 $X$ 及任意固定正单位。采用该稿上游与 [有限格多变量 Lee–Yang 性](../../20261211-tangent-uniqueness/field/first-zero.md)。写零场两点核为 $g_X(|x-y|)^2$，略记 $g=g_X$。取其径向连续版本于正半轴。由 [全尺度二点](../../20261211-tangent-uniqueness/rigidity/upper.md)，有 $1/2<\alpha\le\beta<3/4$ 使
$$
       c (R/r)^\alpha\le g(r)/g(R)\le C(R/r)^\beta
                                  \qquad(0<r\le R).
$$
以下 $h>0$ 为辅助单层实磁源，$F=F_X$ 为每原生体积压强。考察有界支撑的源和长方体增长的极限。令
$$
             Q_X(l)=l^{-3}g_X(1/l)^2\qquad(l\ge1).
$$

## 增长域中的截断二点

对有界非负场 $f$，以 $m_f,\Gamma_f$ 记改权后的均值密度及协方差核，场可先限于有界域。方差的逐项上盖为零场二点，下盖为零。$m_f$ 在有界磁源下由 [撤球估计](scalar.md#极限与均值) 一致有界。这些结论都可先用非负窗在原格传递。按 FKG 和 GHS，沿有界域 $D$ 增长，$m_{h\mathbf1_D}$ 单调增加，$\Gamma_{h\mathbf1_D}$ 逐项非增，分别得到常数 $m_h$ 及平移不变的径向核 $\Gamma_h(x-y)$。这里的单调也可理解为与任意非负测试配对。任意穷尽按包含关系夹住，得平移旋转不变性。下文用 $hD$ 简记 $h\mathbf1_D$。

对长方体 $D$ 三条边同时趋于无穷，不限长宽比，
$$
 \begin{aligned}
       &m_h=F'(h),\qquad
                     |D|^{-1}\int_D|m_{hD}-m_h|\longrightarrow0 ,\\
       &\int\Gamma_h(z)\,dz<\infty,\qquad
       |D|^{-1}\int_{D\times D}
                 \big(\Gamma_{hD}(x,y)-\Gamma_h(x-y)\big)\,dx\,dy
                                       \longrightarrow0 .
 \end{aligned}                                                       \tag{1}
$$
第一行由内部点周围固定大立方的均值下盖、全域上盖与 [压强一阶导](scalar.md#极限与均值)。严格地说，对内区每枚单位小格先在其周围固定大立方求平均，再送大立方增长，可以避免选择单点版本。$\int\Gamma_h<\infty$ 由
$$
       |D|^{-1}\int_{D\times D}\Gamma_h(x-y)\,dx\,dy
        \le |D|^{-1}\operatorname{Var}_{hD} X(\mathbf1_D)
        \le \frac1{h|D|}\int_D m_{hD}
$$
后取极限，末式用 GHS。

为证第二行的余项，另取任一有界长方体 $D'\supset D$。对 $s$ 在 $h$ 的小正邻域，令
$$
       b(s)=|D|^{-1}\int_D(m_{sD+h(D'\setminus D)}-m_{sD}).
$$
对新增外场由 GHS 凹性和 FKG，
$$
        0\le b(s)\le \max(1,h/s)\,
                          |D|^{-1}\int_D(m_s-m_{sD})=o(1)
$$
于每一固定 $s$，且不依 $D'$。又 $|b''(s)|\le C_h$。说明这个一致性。把对数配分 $\Lambda(zD+h(D'\setminus D))$ 减去其在 $z=h$ 处的值。它在 $|z-h|<h/2$ 内有全纯分支。由多变量 Lee–Yang，零源站先加正源再用 Hurwitz，固定物理域下的原格极限由绝对窗指数矩给局部一致收敛，正实轴排除恒零。对数增量的实部由实磁源增量上盖，至多 $C_h|D|$，因为只改动 $D$ 内的源，沿实段积分时单点均值一致有界。于是较小圆盘内各固定阶导数为 $O_h(|D|)$，可把实部上盖减去该增量后用右半平面的圆盘映射和 Cauchy。同理对无外场项。故 $b'(h)=o(1)$，由固定小步长的差商再送步长到零得到。$-b'(h)$ 正是 (1) 第二行余项将 $\Gamma_h$ 换成 $\Gamma_{hD'}$ 后的值。送 $D'$ 穷尽即得。此处用到了非负场的逐项 GHS 序，没有把两核之差预设为正算子。

## 截断谱的径向上盖

有
$$
           0\le\widehat\Gamma_h(q)\le C_h Q_X(|q|)
                                          \qquad(|q|\ge1).           \tag{2}
$$
给出证明。$\Gamma_h$ 为实正定核，又因对称大立方内的常磁源保留反射正性，中心化后再取极限，$\Gamma_h$ 也反射正。令
$$
                a(t)=\int_{\mathbb R^2}\Gamma_h(y,t)\,dy .
$$
它非负、偶且可积。取半轴上的任意有界紧支测试及横向大正方形指标，反射二次式除以横向面积再取极限。由可积性，核 $a(t+s)$ 在正半轴上给非负二次式。

因此 $\widehat a(\xi)$ 随 $|\xi|$ 非增。具体地，取 $\delta>0$，
$$
        a_n=\delta^{-1}\int_0^\delta\!\int_0^\delta
                                     a(n\delta+s+t)\,ds\,dt ,
                          \qquad n\ge0 .
$$
$(a_{i+j})$、$(a_{i+j+1})$ 均半正定，后一式只须把测试向右平移 $\delta/2$。故 $a_n=\int_0^1 v^n\,d\rho(v)$。确实在 $\langle e_i,e_j\rangle=a_{i+j}$ 的空间取右移算子 $S$。它对称且非负，零向量的像也为零，因为 $\|Su\|^2=\langle u,S^2u\rangle$。每个有限向量的 $\|S^k u\|$ 有界而对数凸，故不增，谱定理可用。又 $\sum_{n\ge0}a_n<\infty$。于是
$$
     \sum_{n\in\mathbb Z}a_{|n|}e^{in\theta}
              =\int_0^1\frac{1-v^2}{1-2v\cos\theta+v^2}\,d\rho(v)
$$
在 $0\le\theta\le\pi$ 非增。取 $\theta=\delta|\xi|$ 并送 $\delta$ 至零。左边趋于 $\widehat a(\xi)$，因为正半轴的三角核平移相加除最初长度 $2\delta$ 外等于一，指数相位误差至多 $2\delta|\xi|$，端部用可积性。故 $\widehat\Gamma_h$ 径向非增。最后用零场上盖，
$$
        l^3\widehat\Gamma_h(l e_1)\le C\int e^{-|q|^2/l^2}
                             \widehat\Gamma_h(q)\,dq
               \le C l^3\int e^{-c l^2|x|^2}g(|x|)^2 dx
               \le C g(1/l)^2 .
$$
这证明 (2)。在全频上另有 $\|\widehat\Gamma_h\|_\infty\le\|\Gamma_h\|_1$。

## 一个单位胞的重复

令 $U$ 为单位立方，$w$ 为其上实有界窗，$\widetilde w$ 为逐轴镜射延拓到全空间的周期窗，三轴周期二，傅里叶系数 $\widetilde w_p$ 按周期体积平均，$p\in\pi\mathbb Z^3$。以 $\mathcal P(w)$ 表把 $w$ 这样重复后，在三轴均由完整偶数个单位胞组成的长方体 $D$ 上，$\Lambda(\widetilde w\mathbf1_D)/|D|$ 的共同上极限，三边均趋于无穷。若 $\|w\|_\infty\le h/8$，则
$$
  \boxed{\quad
      \mathcal P(h+w)
          \le F(h)+F'(h)\int_U w+
           \tfrac12\sum_{p\in\pi\mathbb Z^3}
                         \widehat\Gamma_h(p)|\widetilde w_p|^2
                          + C_h\|w\|_\infty^3 .
               \quad}                                               \tag{3}
$$
用 (1) 处理有限域常源配分的一、二阶导数。二阶项换为全域协方差核后，用可积性让相对位移保持在固定范围再去掉截断，剩下周期自相关的 Fourier 展开即上式。余项用 (1) 证明内的全纯估计，此次在 $\widetilde w/\|w\|_\infty$ 的实方向改变 $h$。取 $-h$ 时由翻号得到对应的一次项反号。

对任一单位立方网格中有限多个胞上给定的实有界窗 $f_i$，
$$
               \Lambda\Big(\sum_i f_i\mathbf1_{U_i}\Big)
                             \le\sum_i\mathcal P(f_i).              \tag{4}
$$
给出镜射步骤。先补零至长方体，沿任一轴分成单位厚的平板。每一板的算子 $T$ 从入面到出面，端点配对是该板势的指数加权。对分段常值有界实磁窗，由 [静态算子](ground.md#实强度与算子) 逐段相乘成立。也可直接在有界端点上定义每板的配对。按 [静态逐段](scalar.md#逐方向分段) 有板算子范数的共同上盖 $e^{\int F(f)}$，有界逼近与固定板指数矩给同一有界算子。它保正，镜射板对应 $T^*$。对相邻各板相乘与条件积分的一致性，用锐面 Markov 及非负端点的单调截幅。于是整盒配分至多为各板范数之积，且
$$
     \log\|T\|=\lim_{n\to\infty}\frac1{2n}
                        \log\langle1,(T^*T)^n1\rangle .
$$
这是正自伴算子的谱定理，真空看到谱顶，因为任意有界向量的幂配对由其上确界平方乘真空配对上盖。右侧正是单板往返镜射的重复。对各重复长方体再分别沿第二、第三轴作同样的操作。每次沿新轴把重复长度取任意大，最后可用三条边同时充分大时的每体积上确界，再送共同下限趋于无穷。各轴镜射彼此交换，原盒体积按单位胞分摊，得到 (4)。这里不要求预先证明一般周期实源的热力学极限。

## 定位高频

固定 $\psi$ 光滑支在 $U$ 内，$l\ge1$，$v$ 是全空间上实二次可积函数，Fourier 支在 $l\le|q|<2l$。以 $w=\psi v$ 代入 (3)，有
$$
      \sum_p\widehat\Gamma_h(p)|\widetilde w_p|^2
                  \le C_\psi Q_X(l)\|v\|_2^2,\qquad
            \|w\|_\infty\le C_\psi l^{3/2}\|v\|_2 .                 \tag{5}
$$
高于 $l/2$ 的周期频率用 (2)、滑动幂及 Parseval。低于 $l/2$ 的每枚系数是有限个 $\widehat{\psi v}$ 在该频率的坐标变号像上的值之和，带有模有界的相位系数。由 $\widehat\psi$ 快降及 Cauchy，每项为 $O_N(l^{-N}\|v\|_2)$ 于任意固定 $N$，频率数至多 $C l^3$。最后一个无穷范数界直接由频带体积。平移全部测试时常数不变。

## 用同号矩阵序去掉三次项

如果另采用 [自由鬼点投影 (1)](../riccati.md#有限图的单侧矩阵序) 的候选输入，(3) 还有一个不含三次项的版本。对任意 $0<h_0\le h$ 及满足 $w\ge h_0-h$ 的实有界窗，
$$
  \boxed{\quad
      \mathcal P(h+w)
          \le F(h)+F'(h)\int_U w+
           \tfrac12\sum_{p\in\pi\mathbb Z^3}
                         \widehat\Gamma_{h_0}(p)|\widetilde w_p|^2 .
               \quad}                                               \tag{6}
$$
这里 $w$ 本身可有两个符号，只要求全程背景不低于 $h_0$。证明在有限格把全部非负磁源接到同一个自由鬼点 $g$。对有号线性读数 $Y$，给定鬼点为正后的方差为
$$
                   E_0(Y-m\sigma_g)^2,\qquad
                      m=E_0(Y\sigma_g).
$$
增广图上的 $E_0$ 无场。对任一磁源作正向微分即增加 $(i,g)$ 这一条边。$m$ 的微分项消失，按所引稿 (1) 应用于增广图和 $Y-m\sigma_g$，其边微分不超过
$$
           2E_0[(Y-m\sigma_g)\sigma_i]\,
                       E_0[(Y-m\sigma_g)\sigma_g]=0 .
$$
故在非负背景间有二次型意义的截断磁方差序，允许 $Y$ 有号。传至任一固定 $D$ 的切线后，$\Lambda(hD+u\widetilde w\mathbf1_D)$ 在 $0\le u\le1$ 的二阶导数不超过 $\operatorname{Var}_{h_0D} X(\widetilde w\mathbf1_D)$。积分再用 (1) 及周期展开即得 (6)。在 [逐频测试](shell.md#测试条件平均) 及 [全频测试](grid.md#同时测试所有频带) 中可用 $h_0=h/2$ 与 (6)，只需保持磁窗扰动上确界足够小。该推导不在变号背景之间比较协方差矩阵。
