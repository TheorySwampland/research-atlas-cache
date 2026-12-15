# 在对数长度表上比较两盘之间的公切线

采用[一根直扫的零面公式](../../20261214-fixed-point-subtraction/work/sweep.md)、[接触传递](../../20261214-fixed-point-subtraction/work/transfer.md)、[条带率传递](../../20261214-fixed-point-subtraction/work/striprate.md)、[固定场的直扫饱和](../../20261214-fixed-point-subtraction/work/vary.md)及所引的候选前件。用[支撑方向](support.md)、[单凸起 (N) 和两盘导数 (O)](arc.md)，加上同一枚固定场在宏观伸长量上的取等。以下不假定原格首斜率 $rL(r)$ 有一致上界。

## 一条对数表与所需端值

令 $N=e^t\to\infty$，磁场趋同一个伸缩固定点 $Q$，且
$$
            \lim_{h\downarrow0}\frac{d_Q(s;h,\infty)}h=i_Q(2s)
                              \qquad(s>0).                         \tag{1}
$$
取 $B=N\beta,\ r=N\rho$，$(\rho,\beta)$ 在 $0<\rho<\beta$ 的任意固定紧子集上。设 $\Delta=B-r$。直长
$$
          l=N e^{-ut},\qquad 0<u_0<u<u_1<1/2 .
$$
以 $w(u)$ 为非负光滑紧支密度，以 $\varphi(\rho,\beta)$ 为同样的半径密度，合写参数积分 $\langle\cdot\rangle$，均归一。允许 $l$ 另乘固定正常数。写 $s_{\rm disk}$ 为盘熵，$a$ 为面积常数，记
$$
 \begin{split}
    b(s)&=s_{\rm disk}(s)-as,\qquad
    J_s(l)=f_s(l)-s_{\rm disk}(s)-al/\pi,\\
    M_s&=\int_0^{l/2} x g_s(x)\,dx,\qquad
    \mathcal H_s(l)=b(s)+2\pi M_s.
 \end{split}
$$
$g_s$ 是半径 $s$、两端相等的圆头条在上直边的根增量。用到的另一项端值前提单列为
$$
         \limsup_{t\to\infty}
                   \langle\mathcal H_B(l)-\mathcal H_r(l)\rangle\le0.
                                                                    \tag{2}
$$
只需同一列的这个有向估计。后文给不使用 (2) 时仍成立的不等式。另由[固定起点经验饱和](../../20261214-fixed-point-subtraction/work/equalrate.md)已有
$$
  b(Ns)=o(t),\qquad
           \int_{cN}^{CN} L(v)\,dv=o(t)
                     \quad(0<c<C<\infty).                         \tag{3}
$$
第一式在正紧段一致。第二式由 $b'=\pi(L-i_{\rm lat}(2\,\cdot))$ 与 $i_{\rm lat}(w)\le C/w$。以下所有 $o(1)$ 都沿本节所定列。

## 靠近圆盘的凸体加线段

若 $K_N/N$ 在 Hausdorff 距离下趋于半径 $s>0$ 的盘，允许中心平移，$e_N$ 任意单位方向，则
$$
       \boxed{\quad
        \liminf_N N\left[\left.\partial_z\right|_{0+}
                          S(K_N+[0,z]e_N)-a/\pi\right]\ge0 .
                     \quad}                                       \tag{4}
$$
这里只考虑有内点的凸体。特别对一族都在逼近圆盘的凸体，只要盘径在正紧段，负部一致趋零。

固定 $h,H>0$。两臂从 $K_N$ 平行扫出 $Nh,NH$。同[线段斜率 (1)](support.md)，以 $p(W_N)$ 表垂向投影宽 $W_N$ 的条带率，凹性给
$$
  \left.\partial_z\right|_{0+}S(K_N+[0,z]e_N)
            \ge p(W_N)+\frac{d_{K_N}(Nh,NH)}{Nh}.
$$
这里 $d_{K_N}(Nh,NH)$ 专指两臂给定 $K_N$ 的完整条件互信息，已作格胞平移和转角平均。确实其分子为第一段伸长的熵增减去此前已有长 $NH$ 时的同长度熵增，后者至少 $Nh\,p(W_N)$。下极限时 $N[p(W_N)-a/\pi]\to-i_Q(2s)$。同时
$$
              \liminf_N d_{K_N}(Nh,NH)\ge d_Q(s;h,H) .
$$
这一步不需要新形状的双向恢复。按[内探头下盖](../../20261214-fixed-point-subtraction/work/transfer.md)在极限两臂内取紧含有限探头。凸集的 Hausdorff 收敛及极限盘有内点保证这些探头最终在相应臂内。方向可抽子列收敛，或用转角平均先摆正。对要减去的正距量，原格条件夹在半径 $s\pm\epsilon$ 的盘之间。固定场的盘有外正则性，见[饱和直臂第 1 节](../../20261214-fixed-point-subtraction/work/saturate.md)。探头取一般加厚参数。故仍有上述单侧下盖。在 $Q$ 上先送 $H\to\infty$，再送 $h\downarrow0$ 用 (1) 得 (4)。一致性由抽出坏序列、再抽盘径收敛即得。

## 小凸起的下盖到第一阶

把大盘放在 $(0,-B)$，小盘在 $(l,-r)$，凸包为 $K$。两条外公切线各长 $l$，小帽半角 $\theta=\arctan(l/\Delta)$。写
$$
      E=\mathcal B(K)-b(B),\qquad
                   \mathcal B(V)=S(V)-a|\partial V|/(2\pi).
$$
则一致有
$$
 \boxed{\qquad
       -\frac{b(B)-b(r)}{\pi}-o(1)
                   \ \le\ \frac{\Delta}{l}E\ \le\ o(1).
       \qquad}                                                     \tag{5}
$$
上盖直接用[单凸起 (N)](arc.md)及 (3)。下盖需要比[一般凸起 (6)](support.md)更准确的常数。

取 $n=\lfloor\pi/(2\theta)\rfloor$。在 $2n$ 个等距角方向同作此凸起。各帽接点间的角区间不交，圆周外各新增部分也不交，因每份都在两条切点半径夹住的扇区中。所得 $W$ 为凸体，边界依次为圆弧和公切线，其法向沿全边界单调。由强次可加性及周长的逐项相加，
$$
                   2n E\ge\mathcal B(W)-b(B).
$$
按[支撑方向 (1)](support.md)，$W=D_r+Z$，$Z$ 中心对称。实际上所有圆角半径都至少为 $r$，曲率半径测度可扣去半圈上的 $r\,d\phi$，余下给 $Z$ 的线段长度测度。$Z$ 的线段总长度为 $O(N)$。又有
$$
        D_B\subset W\subset D_{B+\Delta(\sec\theta-1)}
$$
（盘心已移到原点）。故 $D_r+vZ$ 在除以 $N$ 后，于 $0\le v\le1$ 一致贴近半径 $(r+v\Delta)/N$ 的圆盘。由 (4) 沿此路径加入线段的余熵损失合计至多 $o(1)$。也可先将 $Z$ 的长度测度替为原子近似，沿各方向的和使用[一阶有号公式](support.md)。因此 $\mathcal B(W)\ge b(r)-o(1)$。最后
$$
           \frac{\Delta}{2n l}=\frac1\pi+O(\theta),\qquad
                       \theta\,|b(B)-b(r)|=o(1).
$$
这证明 (5)。此处加盘的起点是 $D_r$，不能用 $b(B)$ 代替 $b(r)$。


## 两份一阶导数的相加

以 $g(x)$ 记 $K$ 在上公切线的根读数，从大圆接点起算。大圆和小圆的露出帽上，分别从上接点向各自帽中量角 $\phi$，写相对整盘的熵增降幅为 $\delta_{B,r}(\phi),\delta_{r,B}(\phi)$。同顶嵌套给
$$
    T_r\subset K\subset T_B,\qquad
          g_B(x)\le g(x)\le g_r(x).
$$
其中 $T_s$ 的上直边都是 $[0,l]\times\{0\}$。对应的单圆帽有
$$
 \begin{split}
    \delta_{B,r}(\phi)&\le\delta_{B,B}(\phi)
                                      &&(0<\phi<\pi-\theta),\\
    \delta_{r,B}(\phi)&\ge\delta_{r,r}(\phi)
                                      &&(0<\phi<\theta).
 \end{split}
$$
确实在各自的这段弧上根位置相同，可直接使用条件包含。令
$$
 \begin{split}
    A&=\int_0^l(l-x)[g(x)-g_B(x)]\,dx,\qquad
    D=\int_0^l x[g_r(x)-g(x)]\,dx ,\\
    W&= lB\int_0^{\pi/2}(\delta_{B,B}-\delta_{B,r})
                      +lr\int_0^\theta(\delta_{r,B}-\delta_{r,r}),\\
    T&= lB\int_{\pi/2}^{\pi-\theta}\delta_{B,r}
                           +lr\int_\theta^{\pi/2}\delta_{r,r} .
 \end{split}
$$
角积分都用 $d\phi$。上面四项非负。对两个盘心固定的导数，
$$
         D_B=\partial_B-\frac{\Delta}{l}\partial_l,\qquad
         D_r=\partial_r+\frac{\Delta}{l}\partial_l.
$$
由[圆心固定的单端公式 (O)](arc.md)，
$$
\boxed{\begin{split}
      A+D+W={}&-\Delta E_l+\frac l2(E_B-E_r)
              +\frac {l\theta}{2\pi}\,[b'(B)+b'(r)]\\
             &+\frac l4[\partial_r J_r(l)-\partial_B J_B(l)]+T .
\end{split}}                                                       \tag{6}
$$
这里 $E_l,E_B,E_r$ 是以 $(B,r,l)$ 为坐标的偏导。对大帽先用 $D_B[\mathcal B(K)]$ 减同一端与自身等半径时的单端导数，后者为 $[b'(B)+\partial_BJ_B(l)]/2$。小帽按相反次序。两式分别乘 $l/2$ 即得 (6)。角系数来自大帽的半张角 $\pi-\theta$ 和小帽的半张角 $\theta$。等半径时的减项各取半个圆帽，未将上下两个接点算作一处。

### 角尾只付一次

由同顶比较，大帽多出的角区反射后至多以 $\delta_{B,B}$ 在 $[\theta,\pi/2]$ 上的积分支付。记 $l_{\max}=N e^{-u_0 t}$。对 $s=B,r$，$\delta_{s,s}(\phi;l)$ 随 $l$ 增加。由 $\theta\ge c l/N$ 和 $du=-dl/(tl)$，
$$
 \int w(u)\,l s\int_\theta^{\pi/2}
                \delta_{s,s}(\phi;l)\,d\phi\,du
       \le\frac{C Ns}{t}\int_0^{\pi/2}
                  \sin\phi\,\delta_{s,s}(\phi;l_{\max})\,d\phi
       \le \frac{CN L(s)}t .
$$
第一步将角度固定，$l$ 积分区间的长度至多 $CN\sin\phi$。故 (3) 给 $\langle T\rangle=o(1)$。这一做法直接解决[同尺度正差 (P)](arc.md)中随小角放大的那一次无权亏量。

### 参数分部

(6) 中乘 $l$ 的半径导数对 $\rho,\beta$ 分部，只须 (5)、$|J_s(l)|\le l[L(s)+i_{\rm lat}(2s)]$ 和 (3)。各项都是 $o(1)$。含 $b'$ 的项直接由 (3) 给同一结论。长度导数则给
$$
    \int w(u)(-\Delta E_l)\,du
          =-\int [w(u)+w'(u)/t]\,\frac{\Delta}{l}E\,du .
$$
由 (3)、(5)，$w'/t$ 项绝对值趋零。故
$$
                \langle A+D+W\rangle
                         \le \frac1\pi\langle b(B)-b(r)\rangle+o(1).
                                                                    \tag{7}
$$

## 两个半边的重数

设
$$
 \begin{split}
    V={}&\int_0^{l/2}(l-2x)[g(x)-g_B(x)]\,dx\\
      &+\int_{l/2}^l(2x-l)[g_r(x)-g(x)]\,dx .
 \end{split}
$$
精确相加给
$$
     A+D=V+\int_0^l\min(x,l-x)[g_r(x)-g_B(x)]\,dx
          = V+2(M_r-M_B).                                        \tag{8}
$$
首矩 $M_s$ 只取半条边，因此这里的二倍不可漏掉。结合 (7)，
$$
    \boxed{\qquad
          0\le\langle V+W\rangle
               \le\frac1\pi\langle\mathcal H_B(l)-\mathcal H_r(l)\rangle
                                    +o(1).
                 \qquad}                                         \tag{9}
$$
在 (2) 下，两类非负的直边误差和两类非负的帽误差都消失。同时 (5) 的下盖在表平均下取等。若再用[中段消失](middle.md)所列的相应表结论，则可将 $V$ 中两处权分别换成 $l$。在 $x<l/4$ 和 $x>3l/4$ 原权至少 $l/2$，中间在整条上用 $g_r$ 的中段上盖。大帽的 $W$ 还可增加 $[\pi/2,\pi-\theta]$ 上的同顶比较差，仍由角尾支付。

**范围。** (6) 对任一给定 $B,r,l$ 成立。(7)–(9) 只用 (1)、(3) 和光滑表，最后的消失结论另用 (2)。若改取 $1/2<u_0<u_1<1$，由 $0\le g_s\le h(s)\le C/s$ 可直接得 $M_s\le C l^2/s=o(1)$。由[单凸起 (N)](arc.md)的粗下盖亦有 $|\Delta E/l|=o(1)$。这时不需要 (2) 即有 $\langle V+W\rangle=o(1)$，直接用 (6)。本页供同一侧两盘的接头使用。两盘分居直边两侧时的上直边仍须另作比较。
