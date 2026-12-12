# 远参考与大方片上的位置投影

采用[标记运动](motion.md)及[谱带稿](band.md)的参考换元。以下均在任一实际磁切线上，沿用 05 的[半环 (2)][ann]、[两段乘法 (7)–(10)][second]、[法向标记 (4)][measure]、[分离核 (1)–(4)][kernel]和 03 的[质量矩 (1)–(3)][mass]。本页不要求每条切线都有尺度律。

$H=A_1^0$ 为固定的、严格正高度上的非负磁平均，$\pi,M,k$ 采用它作参考。对正方片 $D$，边长 $L$、片心 $o$，取 $H_D=A_L^o$，即正高度、宽度均与 $L$ 同阶、磁总权为 $1/g(L)$ 的同型平均。令 $h_D=b_{H_D}$、$M^D=h_D^2 M$。下文的 $h$ 表正方向，不是外场。

## 同一条远参考方向

存在只定到逐记录正比例的正函数 $h_\infty(y)$，在每个紧集上归一到片心一以后有确定的正上下界，并且
$$
 \boxed{\quad
     E\iint k(y,z)h_\infty(y)h_\infty(z)
       \left|\frac{v(y)}{h_\infty(y)}-\frac{v(z)}{h_\infty(z)}\right|^2
              M(dy)M(dz)\le\mathfrak h(v,v)
                          \qquad (v\in\mathscr V).
 \quad}                                                            \tag{1}
$$
只用比值，不声称 $h_\infty$ 在整个标记空间平方可积。对任意 $D$，在 $D$ 内
$$
   h_\infty(y)/h_D(y)\asymp h_\infty(o)/h_D(o).
$$
常数与 $L$、片心无关。更精确地，取 $P\ge C$，令 $h_{D,P}=b_{A_{PL}^o}$，则
$$
        \frac{h_\infty(y)}{h_{D,P}(y)}
                  =\frac{h_\infty(o)}{h_{D,P}(o)}
                               [1+O(P^{-\epsilon})]\quad(y\in D).
                                                                    \tag{2}
$$

证明取 $b_{A_R^0}$ 在原点的值归一到一，再送 $R\to\infty$。比较共用内区的两枚正外端在半宽 $C L$ 处的预测增量。若外端都在距片心至少 $cPL$ 以外，由[半环相对收缩 (2)][ann]，两份有序增量的比只差 $1+O(P^{-\epsilon})$ 的固定乘子。给定同一底面，把该比较分别配以 $D$ 内任一点 $y$ 和片心上方的正窄窗，再用 FKG。两个比的相对误差仍为这个量级。窄窗送零得到 (2) 的四项商估计，分母参考 $H$ 抵消。于是每个紧片上的参考比有一致乘法 Cauchy 界，所得极限与外端走法无关。再以固定大 $P$ 使用清洁 Harnack 比较 $A_{PL}^o,A_L^o$，得 $h_\infty/h_D$ 的片内比较。若用不同面单位或参考，只需按[参考转换](band.md)乘回比值。可以先对所有有理方片及位置同时取，再用相对梯度的连续版本。

写 $h=b_{A_R^0}$，对每个固定 $R$ 它有全平面确定正上下界且在 $\operatorname{Dom}K$，由[交织与入域][transfer]。$Kh/h$ 为用这枚正磁窗自身作参考的 $b_{A H'}$，其中 $H'=A_R^0$。用[有界势][form]后按 $R$ 换单位，得 $|Kh/h|\le C/R$ 于全平面。将 $v=h a$ 代入[谱带稿](band.md)中的型变换，
$$
  \mathfrak h(v,v)-\int (Kh/h)|v|^2\,d\mu
     =E\iint h(y)^2|D_z a_y|^2 M(dy)M(dz)
        +E\iint k(y,z)h(y)h(z)|a_y-a_z|^2 M(dy)M(dz).
$$
先用测试代数再由共轭延拓。丢掉首项后右侧对 $h$ 的常数归一不敏感。Fatou 给 (1)。

## 带记录的片内投影

任一固定尺度 $L$ 的互不重叠格片划分，令 $\mathcal P_L$ 在给定记录后将每片上的函数按 $L^2(D,M)$ 正交投到 $h_\infty|_D$，不在不同记录间取平均。写 $m_D=M^D(D)$。则
$$
      \boxed{\quad
      E\sum_D m_D\int_D |v-\mathcal P_L v|^2\,dM
                                   \le C\mathfrak h(v,v),\qquad
         E[(L m_D)^q]\le C_q\quad(q\in\mathbb R).
        \quad}                                                     \tag{3}
$$
在 $D$ 内，改用参考 $H_D$ 与 $L$ 为单位，[两根比较][kernel]及[近点界][cell]给 $k^D(y,z)=k(y,z)/(h_D(y)h_D(z))\ge c>0$。这是无量纲的比较，因为用同一磁平均作参考时两种近端的磁单位在商中消去。以 $a=h_\infty/h_D$ 写 (1) 的片内项，
$$
  \iint_{D^2} k^D(y,z)a(y)a(z)
       |v(y)/h_\infty(y)-v(z)/h_\infty(z)|^2 M^D(dy)M^D(dz).
$$
将 $a$ 按片心归一到固定正界，用两次方差公式，所得至少为 (3) 左端该片的固定倍。各片相加用 (1)。质量矩由[小片质量 (1)][mass]在片单位上取固定的小片，负矩只用其中一个，正矩用有限覆盖。物理型在片单位乘 $L$，故质量应为 $L m_D$。

## 多层比较

取共同嵌套的二幂方片，$\mathcal P_L$ 随 $L$ 增大为下降投影。给标记向量 $F$，定义
$$
  N_L(F)^2=
    E\sum_{D:\,\ell(D)=L}
       \frac{\left|\int_D F h_\infty\,dM\right|^2}
            {\int_D h_\infty^2\,dM}
             \left(1+\frac1{L\,m_{\widehat D}}\right)
$$
其中 $\widehat D$ 是唯一的二倍母片。另置
$$
    N_{<1}(F)^2=E\sum_{\ell(D)=1}(1+m_D^{-1})\int_D |F|^2dM .
$$
对 $T\ge1$，有
$$
 \boxed{\quad
      \|\mathbf1_{[0,1/T]}(K)F\|
        \le C\left[
            T^{-1/2}N_{<1}(F)+
               \sum_{1\le L\le T\ {\rm 二幂}}
                           \sqrt{L/T}\, N_L(F)\right].
 \quad}                                                            \tag{4}
$$


在低谱内取单位向量 $v$，则 $\mathfrak h(v,v)\le T^{-1}$。依次配 $F-\mathcal P_1F$，$\mathcal P_L F-\mathcal P_{2L}F$ 及最后一层 $\mathcal P_{L_*}F$，$T/2<L_*\le T$。第一项用 (3) 及带 $m_D$ 权的 Cauchy。中间项配对等于 $\langle \mathcal P_L F,v-\mathcal P_{2L}v\rangle$，用母片的权作同一估计。末层直接用 $N_{L_*}(F)$。这就证明 (4)。单用一个终止尺度作投影会多付一次不必要的尺度损失。

[ann]: ../../20261211-ising-c4-05/annulus.md
[second]: ../../20261211-ising-c4-05/second.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
[cell]: ../../20261211-ising-c4-05/evolution/cell.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
