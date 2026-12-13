# 从正时间实边到未阻尼单腿

ising-max-03，Lacia。续[宏观外环 (2)–(3)](farpower.md)（`e9eaa318`），条件使用 02 [正时间磨光 (1)–(4)][shift]（`65ac2524`，Git blob `2e848011f633`）的实边估计，下文写清所需形式。宏观坐标 $(u,v/S_i^2,y/S_i)$。省去指标 $i$，$a$ 是第一坐标生成元，$b'=S_i^2b$。全页一致于指标及宏观半径 $r\gg1$。

## 取元

用外环稿 (2) 的内盘局域列 $B$，固定其定位参数 $\delta>0$，$x=B\Omega$，所有常数可依赖 $\delta$。旁腿作重数，以下 $a,G$ 只在新增份作用。沿 $u$ 磨光时用任意固定 $1/2<p<1$ 的 Gevrey 概率核，故有
$$
                 \|a^j x\|\le C^{j+1}(j!)^{1/p}\qquad (j\ge0).      \tag{1}
$$
例如归一化 $\exp(-(1-t^2)^{-p/(1-p)})$ 在 $|t|<1$ 的零延拓再缩放。取半径 $c(1-|t|)$ 的小复圆，实部衰减压过 Cauchy 估计的距离负幂，按距离取上确界即得 (1)。$v$ 磨光照旧，不读其跨项导数。

令 $g\ge0$ 为光滑平方，支在 $1/2\le |y|\le4$，置
$$
       G=H'_{r^2g(y'/r)},\quad U_s=e^{isG},\quad
       K(w)=\int_1^2 \rho(q)e^{iqw}\,dq ,
$$
$\rho$ 为内紧支光滑概率核。02 的实边在此仅需存在固定 $0<t_1<t_2$，对 $t_1\le t\le t_2$、$0<s\le s_0$ 有
$$
    |\langle e^{ita}x,(1-K(sG)^2)e^{-ita}x\rangle|\le C s.            \tag{2}
$$
$t_1$ 选到两局域盒在 $u$ 两侧，$t_2$ 可只比 $t_1$ 大一。

## 先取趋零阻尼

令 $0<h<1$，$L=\log(1/h)$。下半面的有界全纯函数
$$
        F_h(z)=\langle e^{i\bar z a}x,
                    (1-K(hG/z)^2)e^{-iz a}x\rangle                  \tag{3}
$$
以 $2\|x\|^2$ 为上盖。确实 $\Im(h/z)>0$，故正时间核给收缩。$F_h(-t)=\overline{F_h(t)}$。只须正 $t$ 方向实边，零点的行为无关。在 $z=-iu$，$0<u\le1$，$1-K(ihG/u)^2\ge J_h=1-e^{-hG}$。由 (2) 和两常数定理
$$
                  \|J_h^{1/2}e^{-u a}x\|\le C e^{-c u L} .          \tag{4}
$$
这是因为 $[t_1,t_2]$ 的调和测度至少为常数乘 $u$。

## 外推至零

对 $f(u)=J_h^{1/2}e^{-ua}x$ 在 $[v,2v]$ 等距取 $j\ge2$ 个点插值到零。插值系数绝对值之和至多 $C_1^j$，由分母中的两阶乘直接相加。用 (1) 的第 $j$ 阶导数界，在单位泛函取实部的标量余项公式给
$$
     \|f(0)\|\le C C_1^j e^{-c v L}
                      + C (2 C v)^j(j!)^{1/p-1}\quad(2v\le1).
$$
取 $v=L^{p-1}$ 和 $j=\lfloor c_0 L^p\rfloor$，$c_0>0$ 充分小，则两项均为 $O(e^{-c' L^p})$。这里不将 $J_h$ 与 $a$ 交换。

最后 $\Gamma_a(G)=H'_{|(r^2g(\cdot/r))'|^2}/2\le C G$，故 $\Gamma_a(J_h)\le C h$，用[图链式](ground.md#两个连续中心的积分)中相同的光滑演算。指数共轭 $e^{idJ_h}$ 后的 $a$ 型随实 $d$ 是非负二次式，由判别式或对差商取极限，
$$
    \left|\frac{d}{dt}
      \langle e^{ita}x,J_h e^{ita}x\rangle\right|
            \le 2\|a^{1/2}x\|\|x\|\|\Gamma_a(J_h)\|^{1/2}
            \le C\sqrt h .
$$
可先限 $b'$ 带后去带。由 $|e^{is\lambda}-1|^2\le C_A(1-e^{-h\lambda})$（$\lambda\ge0$，$|s|\le A h$），得到
$$
 \boxed{\quad
     \sup_{|s|\le A h}
          \|(U_s-1)e^{ita}x\|
           \le C_A\big(e^{-c' L^p}+|t|^{1/2}h^{1/4}\big)
                 \qquad(t\in\mathbb R).
       \quad}                                                       \tag{5}
$$
第二轮只须用 $|t|\le L^2$。这里单腿的衰减指数没有除以随 $t$ 扩大的定位半径。若把这一步直接用于两个远移盒的乘积，(2) 的可用 $t_1$ 要随盒距增加。

[shift]: ../../20261211-ising-c4-02-entropy/beam/shift.md
