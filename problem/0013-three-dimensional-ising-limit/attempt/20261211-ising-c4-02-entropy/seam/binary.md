# 两位置模型在单一条件方向上的排除

ising-c4-02，Lacia。采用 [双位置解析性](cross.md) 和 [内部型等号](../review/internal.md) 的上游候选输入。这里给一个**有额外假设**的排除结果。它允许随机权连续分布。它不要求质量算子在全部内部空间中写成径向微分形式。

## 结论

在伸缩不变概率和增广网下，固定一个 $q>0$，设

* 两份波 $Z=Z_0,Z_q$ 所见的条件位置概率几乎处处恰有两个不同的原子，除此没有质量。波的条件支撑先在每个正长度紧带上定义。
* 给定这两个位置，$Z_q$ 在 $Z$ 非零处是 $Z$ 的标量倍。准确地，在由位置概率生成的交换代数的谱分解中，允许纤维有其它向量，但在 $Z$ 非零的纤维上有 $Z_q=h Z$。这里 $h$ 允许复值。没有对零向量纤维强加此条件。

则 $B=\langle Z,\nu(1)Z\rangle=0$，即 [调和波系数](../harmonic.md) 消失。由伸缩，一枚 $q>0$ 的假设已经沿正倍率搬运。若只对 $(Z_q+Z_{-q})/2$ 假设比例关系，下证最后一步中 $\sin$ 核仍能读出奇部，不能据此作相同推断。

## 两个位置的坐标

假设 $B>0$。由零均值和二阶矩 $\Lambda^2$，条件概率可写成
$$
       p=w\delta_x+(1-w)\delta_{-y},\qquad
       x=\lambda\sqrt{(1-w)/w},\quad y=\lambda\sqrt{w/(1-w)},\quad
       \lambda=\sqrt{xy}=\Lambda ,
$$
其中 $0<w<1$，$x,y>0$。把共同谱取成条件概率本身，所有其余重数放进纤维内。用 $\|Z\|^2$ 加权所得正测度记为 $\zeta$。由伸缩，
$$
               d\zeta=\lambda^{-2}d\lambda\,d\sigma(w),              \tag{1}
$$
其中 $\sigma$ 非零有限，见 [06 的径向分解](../../20261211-c4-06-exterior-response/light/ratio.md#径向分解)。在正负两个位置的开象限内，$K_{0,0}(dx,-dy)$ 恰是 $w(1-w)\zeta$ 的推前。坐标换元是实解析微分同胚。由 [双位置](cross.md)，$d\sigma$ 对 Lebesgue 测度有实解析非负密度，除了离散的零点以外都严格正。此处也可直接采用 [06 的比值密度 (1)](../../20261211-c4-06-exterior-response/light/ratio.md)。在这些正密度开区间上，
$$
                     h=\frac{K_{0,q}(x,-y)}{K_{0,0}(x,-y)}          \tag{2}
$$
给出实变量的解析版本，右边用密度。特别地，那里 $Z$ 几乎处处非零是相对于 $\zeta$ 而言。为避免 $Z_q$ 另在同一开区间内的 $\zeta$ 零集上有质量，注意其双位置密度也绝对连续，且二原子条件下由同一个微分同胚反推。因此在每个正密度区间内把 $Z_q$ 作为 $h Z$ 作局部乘子运算是合法的。

## 紧带上的调和性

取实 $F\in C_c^\infty((0,\infty)\times I)$，这里 $I\Subset(0,1)$ 位于正密度开区间内。它在二原子谱上可由有限个离零紧支光滑剖面读数的光滑函数实现。具体取在 $F$ 支撑对应的正负位置紧集附近分别为一的正、负侧截断 $\chi_\pm$，两者离零，令 $a_\pm=G(\chi_\pm),\ b_\pm=G(t\chi_\pm(t))$。在 $a_\pm$ 都离零时，$x=b_+/a_+,\ y=-b_-/a_-$，再用 $\lambda=\sqrt{xy},\ w=y/(x+y)$。对分母和位置范围加光滑截断，要求两个 $a_\pm$ 均有统一正下界，在原支撑附近保持原值。这给出有界光滑复合乘子，仍记 $F$，在**全部**共同谱上其支撑位于 $\Lambda\ge c_F>0$。不要求二阶矩有统一上界。

记 $A=M^2$，$\Gamma(F,G)=[F,[A,G]]/2$。对同类实乘子，在二原子点上
$$
                       \Gamma(F,G)=\partial_\lambda F\,\partial_\lambda G .
                                                                    \tag{3}
$$
由 [06 的乘法法则](../../20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)，右侧应读条件位置上的一阶导数协方差。两位置上中心化实函数空间为一维，其单位方向是 $t/\lambda$。沿这个方向移两原子保持权重和零均值，速度正是 $\partial_\lambda$，故得 (3)。该结论不要求预先知道权重与 $A$ 强对易。

令 $Z_{r,\epsilon}$ 为 [调和近似](../harmonic.md#调和近似)，$r=0,q$。它满足 $(A+r^2)Z_{r,\epsilon}$ 支在 $\Lambda\le C\epsilon$，在任意 $\Lambda\ge c>0$ 上 $Z_{r,\epsilon}$ 强趋 $Z_r$。对上面那样支在 $\Lambda\ge c_F$ 的乘子，$F Z_{r,\epsilon}\to F Z_r$ 在 $M$ 图范数成立。确实，$\Gamma(F,F)$ 有界且在足够小的 $\Lambda$ 处为零，源也被 $F^2$ 消去。对两近似之差逐项用
$$
    \|(M^2+r^2)^{1/2}F u\|^2
       =\langle u,\Gamma(F,F)u\rangle+
                  \Re\langle (A+r^2)u,F^2u\rangle
$$
即可。$r=0$ 的内部实结构使 $Z_{0,\epsilon}$ 及实剖面都为实，实极化给
$$
           \langle M(FZ),M(G Z)\rangle
                    =\int\partial_\lambda F\,\partial_\lambda G\,d\zeta
                                                                    \tag{4}
$$
并可对第二个乘子复化。

另选实光滑复合乘子 $H$ 在 $F$ 支撑的邻域恒一，支撑仍离开 $\Lambda=0$，在二原子谱上仍紧含于 $(0,\infty)\times I$。这些截断可在同一有限读数的坐标盒内作。对 $u,v\in\operatorname{Dom}M$，
$$
                          \langle M(Fu),M((1-H)v)\rangle=0 .         \tag{5}
$$
取中间光滑函数 $L$，使 $LF=F$ 且 $L(1-H)=0$。将 $[L,[A,L]]=2\Gamma(L,L)$ 的型配在 $Fu,(1-H)v$，乘法一侧为零，另一侧恰剩 (5) 的负值。这里无需一般的局域 Dirichlet 形式假设。

## 径向方程和矛盾

因 $FZ$ 支离零长度，取 $\epsilon$ 足够小，
$$
  \langle M(FZ),M Z_{q,\epsilon}\rangle+
                q^2\langle FZ,Z_{q,\epsilon}\rangle=0 .
$$
按 (5) 可在第二槽乘 $H$。取极限，用 $H Z_q=H h Z$ 及 (4)，得
$$
        \int (\partial_\lambda F\,\partial_\lambda h+q^2Fh)
                     \lambda^{-2}d\lambda\,d\sigma(w)=0 .
$$
$Hh$ 的光滑实现只需在二原子谱上吻合，在有限读数盒中按 (2) 作带截断的相同复合即可。故在正密度区间内
$$
                    -h''+2h'/\lambda+q^2 h=0 ,
$$
撇号只对 $\lambda$。两个解是 $(1+q\lambda)e^{-q\lambda}$ 和 $(1-q\lambda)e^{q\lambda}$。因 $Z_q-Z=-v_q$ 在正谱上是平方可积普通向量，对几乎处处的 $w$ 都有 $\int |h-1|^2 \lambda^{-2}d\lambda<\infty$。无穷端排除增长解，零端定衰减解系数为一，故
$$
                          h=(1+q\lambda)e^{-q\lambda}>0 .
$$

按 [有号和式 (1)](../sum.md) 及 [07 的 $u=0$](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，伸缩和反射给 $\Re\langle Z,\nu(q)Z_q\rangle=0$。反射把 $\nu(q)$ 换成 $\nu(-q)$，这里使用已证的 $h$ 只依赖 $\lambda$，或直接用同一式的伴随取实部。由 (1)，这个实部等于
$$
   \int (1+q\lambda)e^{-q\lambda}
           \left(\int(1-\cos(qt))\,p(dt)\right)
                     \lambda^{-2}d\lambda\,d\sigma(w).
$$
它在零端和无穷端可积，且 $\sigma\ne0$ 时严格正，矛盾。

因此若在一个二原子实现中 $B>0$，两份波在给定位置概率后必须有非平行的内部方向。这只是必要条件。没有排除这些方向，也没有把真实 Ising 的条件位置概率证明为二原子。
