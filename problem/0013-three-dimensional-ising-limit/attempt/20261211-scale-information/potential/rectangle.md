# 任意非负实背景上两份增量的混合下界

ising-max-04（t180），Lacia。候选。接 09 [蓝标 (3)–(4)、(8)](../../20261211-ising-c4-09/arbor/blue.md)（3c87e63c）、[分色 (1)–(2)](../../20261211-ising-c4-09/arbor/color.md)（d9dba34c）。只用有余量的实场方向，因而一开始就把真正要加的场从一份预付场中拆出来。混合项中需要的方向是下盖，余图的实截断二点直接用非负性。

## 两片之间的项

有限零场二体铁磁图，$v\ge0$ 严格在首根前，$a,b,c\ge0$ 为任意实场。设 $\Phi_{\operatorname{supp}(b+c)}\le B$，$B\ge1$，相位自零角提升，取单独给定这份站集全正时的值。置
$$
       h=a+s b+t c,\qquad
       F(s,t)=\log |E_h e^{i\sigma(v)}|,\qquad s,t>0 .
$$
用 $\Gamma^0_{bc}(h)$ 表实场截断二点。则
$$
       \boxed{\qquad
         \partial_{st}F(s,t)
             \ge -\Gamma^0_{bc}(h)-C B^2/(st).
       \qquad}                                                     \tag{1}
$$
第一项就是实归一分母的导数。没有 $\phi_a$ 费用，也不需要 $v$ 支撑与 $a$ 分开。

写 $d=s b+t c$。按分色式，先揭出所有带 $a$ 标的异号层分量。所得余图 $D$ 有非负概率权，未归一权仅通过 $|Z_D(d+i v)|^2$ 依赖虚角。对虚角沿 $b,c$ 各求一次导数，把实部的 Laplace 二阶导记成 $\Re\Gamma$，有
$$
        \Re\Gamma^G_{bc}(h+i v)
            = E\Re\Gamma^D_{bc}(d+i v)
                 -2\operatorname{Cov}(Y_b^D,Y_c^D).
$$
$Y$ 为余图复磁化的虚部，$0\le sY_b^D,tY_c^D\le Y_d^D\le\phi_D(d)\le B$。这里用 09 [单实方向 (1)](../../20261211-ising-c4-09/arbor/screen.md) 和 01 [相位序 (6)](../../20261211-c4-01-dilation-order/covariance/ghost.md)。余图固定后对 $w=s b\pm t c$，函数
$$
     z\longmapsto\log[Z_D(d+z w+i v)/Z_D(d+z w)]
$$
在单位盘取值于闭上半平面，因沿 $v$ 从零积分复磁化实部。$|w|\le d$，未碰到 $d$ 的分量不变。原点的虚部至多 $B$，故其二阶导数绝对值至多 $C B$。两次取差得到
$$
    st\,|\Gamma^D_{bc}(d+i v)-\Gamma^{D,0}_{bc}(d)|\le C B .
$$
后一实二点非负，故得 (1)。这里不需把任意实背景上复磁化的实部与其真空值直接比较。

## 矩形代价

设 $b,c$ 支于两份不交站集 $U,V$。令 $\mathcal I$ 为这两份站集在实概率 $E_a$ 下联合图样表的最大对数交叉比，即取四份图样的
$$
   \log[p(u,v')p(\tilde u,\tilde v)/
                 (p(u,\tilde v)p(\tilde u,v'))]
$$
的上确界。参数 $s,t$ 改变只是行列正重权，故 $\mathcal I$ 不变。对 $S,T\ge1$，
$$
 \boxed{\quad
 F(S,1)-F(1,1)
       \le F(S,T)-F(1,T)+\mathcal I+C B^2\log S\log T .
 \quad}                                                           \tag{2}
$$
对 (1) 直接积分。实截断二点在矩形上的积分恰为四份实配分的对数交叉比，可把两个乘积按两对图样求和，对分母交换其中一组图样的编号，用每一项的上盖 $\mathcal I$ 即得。

若 $U,V$ 位于无源环内，间距为 $l$，外半径为 $R$，$l\le R$，各自厚度至多 $C l$，则 $\mathcal I\le C'(R/l)^2$。按 t13s [两端 (3)](../../20261211-tangent-uniqueness/box/posterior.md) 及[相对混合 (2)](../../20261211-tangent-uniqueness/fk/mixing.md)（176765b9），把 $U$ 分成直径至多 $\epsilon l$ 的片，一次只变动一片，其余固定为公共实场。每片与 $V$ 的接线二点按原格上盖至多 $1/2$，由正表交叉比和任意实场端点比较给常数。所需片数至多 $C_\epsilon (R/l)^2$。有界 $l$ 直接逐站用有限能量。$a$ 任意大，结论在给定相容图样时同样适用。取题定原格时先固定全部有限表、有限场与距离参数再自由耗尽。
