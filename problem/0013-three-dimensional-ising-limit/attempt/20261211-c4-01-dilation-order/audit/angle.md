# 首根附近一组排名的磁谱质量与右侧空隙

本端 ising-01，Lacia。候选。接[截顶传递 (1)、(3)、(5)][cap]、[全排名传递 (4)][transfer]及[两窗谱误差 (1)][block]。把[穿根所得的质量上界](growth.md#两场的余量和留数)改成逐窗不等式。只需大侧下一枚倒根的位置，误差也只按大侧的余谱计算。

## 结论

取 $1<c\le\infty$，将宏观第一场除以 $M(c)$，使截顶最优比为一。$b>1$ 为换单位后宏观反向首根最优比。令 $(Z,W)$ 为同正单位的共同短距极限，允许按[总质量稿 (1)–(5)][mass]的约定共同平移、伸缩及取非零闭包。取非负光滑紧支体窗 $f$，$F_W(f)=1$。记 $M=|f|$，$e=1-1/c$，以及
$$
     L=\frac{4(b+1)}{b-1},\qquad
       J_U(f/x)=\frac12\int_{[0,1]}
                 \left(\frac1{x-\lambda}+\frac1{x+\lambda}\right)
                              d\eta_U(\lambda),\qquad U=Z,W .
$$
这里 $F_Z(f)\le1$，$\eta_U$ 为质量 $M$ 的单腿正谱，在 $\lambda>0$ 处仅支在相应正倒根上。见[总质量谱][mass]、[实极点][pole]。设整数 $k\ge1$，并且
$$
          0<d\le e,\qquad 0\le\delta\le d/(4L),\qquad
          \lambda_{k,Z}(f)\ge1-\delta,\qquad
                     \lambda_{k+1,W}(f)\le1-d .
$$
则
$$
 \boxed{\quad
    \max_{U=Z,W}\eta_U([1-\delta,1])
         \le4 L^2\delta\left(
           \frac M e+\int_{[0,1-d]}\frac{d\eta_W(\lambda)}{1-\lambda}
                         \right).
 \quad}                                                            \tag{1}
$$
特别令 $d=\min(e,1-\lambda_{2,W}(f))$，无需对 $1-F_Z(f)$ 另加小量条件，有
$$
  \boxed{\qquad
     \frac{\max\{\eta_Z(\{F_Z(f)\}),\eta_W(\{1\})\}}{M}
                 \le 8 L^2\frac{1-F_Z(f)}d .
  \qquad}                                                          \tag{2}
$$
这两式不要求支撑大小、方差或总质量有统一上盖。若沿一列截顶值 $c\downarrow1$ 使用，需按该值重新定标 $Z$，并保留 $e$ 的代价。

## 只用一侧的空隙

对任意排名 $j$ 都有
$$
       \lambda_{j,Z}(f)
               \le \max\big(1/c,\lambda_{j,W}(f)\big).            \tag{3}
$$
若 $\lambda_{j,W}(f)>1/c$，这是[截顶序 (1)][cap]的非严格部分，或全排名序。对严格内点，在取闭包时保留严格的入选余量即可。其余情形有 $c<\infty$。取 $1/c<u<1$，远处另放 $j$ 枚彼此远离的小窗，每枚 $W$ 的首根倒数为 $u$。以 $f$ 加上它们为全窗。两侧的交叉二点之和随距离趋无穷而趋零，由[两窗谱误差 (1)][block]的多窗式，各排名趋于各份并表。于是全窗的 $W$ 首枚趋于一，第 $j$ 枚趋于 $u$。故全窗第 $j$ 枚最终位于截顶内部，在 $Z$ 侧的极限至少为 $\lambda_{j,Z}(f)$。比较后让 $u\downarrow1/c$ 即得 (3)。

因此在 (1) 的条件下，$W$ 的第 $k$ 枚也至少为 $1-\delta$，而 $Z$ 的第 $k+1$ 枚至多为 $1-d$。若 $\delta=0$，可用任意充分小的正 $\delta$ 先证，再送至零。

## 在空隙内穿过全部前项

记
$$
    A=\frac M e+\int_{[0,1-d]}\frac{d\eta_W(\lambda)}{1-\lambda},
       \qquad p_U=\tfrac12\eta_U([1-\delta,1]),\qquad
       s=L\delta,\quad \theta=\delta/s=1/L .
$$
取 $\delta>0$，则 $0<s\le d/4$。在 $x=1+s$ 由首根前序，
$$
       \frac{p_Z}{s+\delta}\le J_Z(f/(1+s))
               \le J_W(f/(1+s))\le \frac{p_W}s+2A .
$$
故 $p_Z\le(1+\theta)(p_W+2sA)$。

在 $x=1-s$ 取 $v=f/(1-s)$，两场都恰越过 $k$ 枚根，$F_W(v)<c$。由正分式，
$$
   -J_Z(v)\le\frac{p_Z}{s-\delta},\qquad
   -J_W(v)\ge\frac{p_W}s-2A,\qquad
           J_W(v/c)\le 2A .
$$
确实在余谱上 $1-s-\lambda\ge(3/4)(1-\lambda)$，而 $1-s+\lambda\ge3/4$。最后一式用 $c(1-s)-1=c(e-s)\ge3e/4$，$c=\infty$ 时读作零。若 $p_W>4sA$，由[截顶传递 (3)][cap]在所有反向宏观首根上比较，或用[全排名传递 (4)][transfer]，得到
$$
       -J_Z(v)\ge b(-J_W(v)),\qquad
           p_Z\ge b(1-\theta)(p_W-2sA).
$$
合并两次上盖及下盖，因 $b(1-\theta)-(1+\theta)=3(b-1)/4$，有 $p_W\le LsA$。若 $p_W\le4sA$ 也有此式。故 $p_Z\le2LsA$，代入 $s=L\delta$ 即为 (1)。

取 $k=1$、$\delta=1-F_Z(f)$。若 $\delta\le d/(4L)$，由 $A\le 2M/d$ 得 (2)。其余情形用谱总质量即足够。这里即使正根簇内的间距趋零，估计中也没有除以簇内间距。

## 局部法向的代价

在上述 $F_W(f)=1$ 的单位下，另取 $g_Z(1)=1$。若 $F_Z(f)\ge1/2$ 且 $0\le h\le f$ 明确满足[子窗删差 (1)](../walk/filter.md#结论)的共同紧支及局部小条件，并有 $D_h F_Z(f)\ge\kappa>0$，则
$$
          \min(e,1-\lambda_{2,W}(f))
                         \le C_{\kappa,b}\, M\,(1-F_Z(f)).
                                                                    \tag{4}
$$
确实对 $f,h$ 同除以 $F_Z(f)$，法向导数不变，局部条件只改变共同常数。所引稿 (2) 给 $\eta_Z(\{F_Z(f)\})$ 共同正下盖，再用 (2) 即得。常数另依赖固定局部模和支撑。此处要求 $h$ 是子窗，未把 (4) 的速率直接用于独立外加探针。

[cap]: ../covariance/cap.md
[transfer]: ../rank/transfer.md
[block]: ../rank/block.md
[mass]: ../rank/mass.md
[pole]: ../../20261211-scale-rigidity/zero/orthogonal.md
