# 奇位置差在梯度正交补中也保留全磁方差

**条件定理。** 沿用[任意有号窗上盖 (1)](isotropy.md)、[固定频环检测 (1)](frequency.md)、本端[位置配对 (1)–(2)](../mirror/motion.md)、[单点三次核 (2)–(3)](../mirror/band.md)、[奇差 (1)–(6)](../mirror/current.md)、[联合入域 (1)](../mirror/domain.md)及上游候选输入。$K$ 是标记生成元，$A$ 是物理生成元，$\Pi$ 投至标记空间的闭梯度子空间。对面磁窗 $f$，
$$
      \mathcal Z_i(f)=(1-\Pi)C_i(f),\qquad
      U(f)=V(f)-(1-|\mathbf p|^2/(2 A^2))\xi(f).
$$
$C_i(f)$ 是本端奇差稿的负阶极限。全程使用同一条实际归一磁切线，不假设有尺度律。

## 结论

存在一致 $0<c<C<\infty$，使任意实或复有号磁窗 $f$ 有
$$
 \boxed{\qquad
        c\|\xi(f)\|_2^2\le
            \sum_i\|K^{-1/2}\mathcal Z_i(f)\|_{\mathscr E}^2
                             \le C\|\xi(f)\|_2^2 .
 \qquad}                                                           \tag{1}
$$
上、下盖都允许按**真实磁方差**作完备化。上盖已由前页得到。这里的正交补在联合标记空间中取，不是[非线性频带](spectrum.md)中的标量磁线性正交补。后者在有尺度律时为零，本页的下盖在有尺度律时仍成立。

## 检测测试的联合能量

用[固定频环检测](frequency.md)的同一份 $s,h,\Phi$，取 $u=P_s\xi(h)$，$v=\Phi(u)$，$v_z$ 表 $v$ 的水平平移。对光滑紧支 $a$，令
$$
        v[a]=\int a(z)v_z\,d^2z,\qquad
                   Z_i w=(1-\Pi)Y_i D w .
$$
$Y_i$ 是标记位置乘子。则
$$
 \boxed{\qquad
           \sum_i\mathfrak h(Z_i v[a],Z_i v[a])
                          \le C_{s,h,\Phi}\|a\|_{L^2(d^2x)}^2 .
 \qquad}                                                           \tag{2}
$$
证明先看单个 $v$。有 $D v=\Phi'(u)b_u$，其中 $b_u=Du$。由[联合入域](../mirror/domain.md)及乘积律，相应的对称二位置微分为
$$
         c_v(y,w)=\Phi'(u)c_u(y,w)
                          +\Phi''(u)b_u(y)b_u(w).
$$
在联合型上，$Y_i Dv$ 属于型域。确实 $Y_i b_u$ 已在型域。乘有界系数 $\Phi'(u)$ 时跳跃部分只乘同一面系数，记录微分新增项的平方积分至多
$$
             C_\Phi E\!\left[
               \int |y|^2 b_u(y)^2 M(dy)\int b_u(w)^2 M(dw)\right].
$$
此量有限。用 $u$ 自己的正磁参考时，第一份标记在单位远格的任意固定有限阶质量范数至多 $C_{s,h,n}(1+|y|)^{-4p}$，见 07 [全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)的最后一节，$p>1$。带 $|y|^2$ 在二维仍可和。也可直接在原有参考下用 $b_u$ 的全局上盖。在有界位置截断时先用有界型域元的乘积法则，再以该费用去掉位置截断。于是本端[位置配对 (1)](../mirror/motion.md)中相同的反对称微分给出
$$
     \sum_i\mathfrak h(Z_i v,Z_i v)
                 =\tfrac12 E\iint |y-w|^2 |c_v(y,w)|^2 M(dy)M(dw).
                                                                    \tag{3}
$$
平移这些式子时，$Y_i$ 增加常数乘 $D v$，经 $1-\Pi$ 消去。在任意固定的有界平移范围内，$Y_i Dv_z$ 的型范数一致有界，故可按 $a$ 积分，微分及投影与积分交换。取 $c_{v[a]}=\int a(z)c_{v_z}\,d^2z$，即得 (3) 的相同形式。

说明 (2) 不支付平移范围。记 $d=|y-w|$，
$$
       R=1+\max(|y-z|,|w-z|),\qquad
                  L=1+\min(|y-z|,|w-z|).
$$
则有
$$
       \frac{E[|c_{v_z}(y,w)|^2 M(dy)M(dw)]}{d^2y\,d^2w}
           \le C_{s,h,\Phi}
                \begin{cases}
                    R^{-6}d^{-3},&d<c_0 R,\\
                    R^{-6}L^{-3},&d\ge c_0 R .
                \end{cases}                                       \tag{4}
$$
第一项 $c_{u_z}$ 直接用单点三次核或 07 全平面尾。对 $b_{u_z}(y)b_{u_z}(w)$，小 $d$ 且 $R$ 有界时，两份梯度都有确定上盖，标记的二次均值密度上盖用 03 [曲线 (3)](../../20261211-ising-c4-03-even-channel/curve.md)。其余位置需保留远端平方振幅。以 07 全平面尾的分段记号为准，将参考取在 $z$ 上方固定高度。先固定足够小的两端窗宽 $\lambda,\lambda'$，以 $d_2(\lambda)d_2(\lambda')$ 乘两份条件协方差的平方。$d<c_0R$ 时两份协方差分别由 $C U W Z$、$C V W Z$ 上盖，其中 $U,V$ 是两处到 $d$ 的近段，$W$ 从 $d$ 到 $R$，$Z$ 从原点端的单位尺度到 $R$，这里原点指平移后的 $z$。振幅均有常数上盖，故 $W^4 Z^4\le C W^2 Z^2$。各段取互离可比替身，平均后为
$$
          C d^{-6}(d/R)^3 R^{-3}.
$$
$d\ge c_0R$ 时令较近的一端为 $y$，记 $U$ 为其到 $L$ 的近段，$V$ 为远端到 $R$ 的近段，$Z$ 为 $z$ 端从单位尺度到 $L$ 的振幅，$W$ 为 $L$ 到 $R$ 的共同轴段。协方差上盖分别为 $C U Z$ 和 $C V W Z$。用 $Z^4\le C Z^2$，相对混合分开后费用至多
$$
              C L^{-3}R^{-3}(L/R)^3 L^{-3}
                       = C R^{-6}L^{-3}.
$$
固定比例的有限档用常数，有限高度磁窗可以用覆盖其固定紧支的小壳及固定倍率 Harnack，常数依 $s,h$。小 $d$ 且 $R$ 有界已由曲线稿得到。由平方标记有限宽度逼近及局部高矩，得到 (4)。

对右端的平方根，固定 $w-y$ 后视为 $y-z$ 的核 $P_d$，按[谱带稿 (2)–(3)](../mirror/band.md)的同一积分有
$$
                \|P_d\|_1\le C_{s,h,\Phi}
                      \begin{cases}
                          d^{-3/2},&d\le1,\\
                          d^{-5/2},&d\ge1 .
                      \end{cases}
$$
先在位置对的条件二次空间用三角不等式，再在 $y$ 上用 Young 卷积估计。(3) 的右端至多为 $C\|a\|_2^2\int_0^\infty d^3\|P_d\|_1^2\,dd$，得 (2)。

## 奇差配对

本端[奇差稿 (6)](../mirror/current.md)对 $v[a]$ 仍成立，
$$
         2\langle U(f),v[a]\rangle
                   =\sum_i\langle\mathcal Z_i(f),Z_i v[a]\rangle .
                                                                    \tag{5}
$$
确实在该式证明的正高度阶段，只需要 $w=v[a]$ 在 $\operatorname{Dom}D$ 且 $Y_i Dw$ 在标记型域。具体将[位置损失 (3)–(4)](loss.md)的 $W u_t(f)$ 与 $w$ 配对，二次位置权按有界截断先作分部积分然后取强极限，所得为 $\sum_i\langle Y_i Du_t(f),Y_i Dw\rangle$。另一个 $B_i A^{-1} B_i$ 项按损失稿的 $B_i$ 图逼近，对每份逼近可先将 $Y_i$ 移到 $Dw$ 上。图逼近也在物理型范数收敛，这是对正时间积分 $\int_t^\infty\partial_i P_r\xi(f)\,dr$ 用 $\|D\partial_iP_r\xi(f)\|\le C_f r^{-3/2}g(r)$ 求尾。故该项给 $\langle\Pi Y_i Du_t(f),Y_i Dw\rangle$。相减、除以 $t$，左边用损失稿的强入口，右边用奇差稿 (5) 的联合型对偶收敛，得 (5)。

由齐次能量对偶及 (2)，
$$
        |\langle U(f),v[a]\rangle|
             \le C_{s,h,\Phi}\|a\|_2
                    \left(\sum_i\|K^{-1/2}\mathcal Z_i(f)\|^2\right)^{1/2}.
                                                                    \tag{6}
$$
这里 $f$ 可为任意实 Schwartz 窗，$a$ 也可先取光滑紧支再延至 Schwartz 窗，左边由 $\|v_z\|_2$ 有界及 $a$ 的一次收敛传递。

## 取频带

若 $\widehat f$ 支在频带 $1\le|\omega|\le2$，在 (6) 取 $a=f$。由[频率稿 (1)](frequency.md)和 $v$ 的平移定义，
$$
       |\langle U(f),v[f]\rangle|
                =\left|\int|\widehat f(\omega)|^2
                         \widehat D_v(\omega)\frac{d^2\omega}{(2\pi)^2}\right|
                     \ge c\|f\|_2^2 .
$$
故 (1) 在此频环上成立，因为磁方差与面积二次范数平方一致可比。复窗可分实虚或直接用酉配对。换到 $X_{[r]}$ 时，$C_i(f)$ 按 $r^{-1/2}g(r)$ 及新窗 $r^2 f(r\,\cdot)$ 换元，$K^{-1/2}$ 再给 $r^{1/2}$，$\Pi$ 在酉识别下不变，故原二次范数与磁方差都有相同的 $g(r)^2$ 因子。所有二幂环于是具有同一常数。由[有号上盖](isotropy.md)及平移相容性，频率互不相交的各窗在所得标记空间中正交。固定频带边缘可按方差范数逼近，磁谱没有原子及圆周质量。逐档求和及稠密性得到 (1)。

(1) 证明在任何切线上位置奇差留在梯度以外的部分都不能对磁方差退化。它没有给出 $\langle U(f),b\,\xi(f)\rangle$ 的足够下盖，仍不能替代[二阶符号](loss.md#单窗符号还需比较的两个量)。
