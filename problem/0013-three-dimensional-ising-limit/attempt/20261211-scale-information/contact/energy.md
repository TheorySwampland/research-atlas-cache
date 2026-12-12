# 用同一族变分值读取磁荷、首根和三次项

ising-max-04（t180），Lacia。候选。接[倒数凹性 (1)–(5)](resistance.md)与[有限水平 (1)](level.md)。场 $X$ 如该两稿。每份 $f_i$ 先取非负光滑紧支窗，$\int f_i=1$，不要求互斥。有限族、各份固定，$u(t)=\sum t_i f_i$。首根可见和单纯性沿用 01 [终端严格性](../../20261211-c4-01-dilation-order/terminal/strict.md)、[截顶 (1)](../../20261211-c4-01-dilation-order/covariance/cap.md) 的前提，径向磁荷正分式用[单腿](../../20261211-conformal-locality/choice/magnetic/odd.md)。

## 定义和反演

设 $y$ 是份上的严格正概率，$0\le x\le1$，在 $F_X(u)=1$ 时置 $1/J_X(u)=0$。定义
$$
   E_X(y,x)=\inf_{t_i>0,\ F_X(u(t))\le1}
     \left(\sum_i\frac{y_i^2}{t_i}-\frac{x}{J_X(u(t))}\right),
             \qquad B_X(y)=E_X(y,0).                              \tag{1}
$$
对 $x$ 凹且非增。$E_X(y,1)=0$，因为 $J_X(u)\ge\sum t_i$，且可取 $t=\epsilon y$ 送零。$x<1$ 时括号内至少 $(1-x)\sum_i y_i^2/t_i$，故极小点取得。

同一有限族上，给定 $t>0$，
$$
 \boxed{\begin{aligned}
      F_X(u(t))&=\sup_y\frac{B_X(y)}{\sum_i y_i^2/t_i},\\
      \frac1{J_X(u(t))}
          &=\inf_{y,\ 0<x\le1}\frac{\sum_i y_i^2/t_i-E_X(y,x)}x
                                  &&(F_X(u(t))<1).
 \end{aligned}}                                                     \tag{2}
$$
第一式归一到 $F_X=1$ 时由可行性得上盖。取 $a_i=D_{f_i}F_X(u)$，$y_i=t_i\sqrt{a_i}/\sum t_j\sqrt{a_j}$ 即达等，因任意可行 $s$ 有 $\sum_i a_i s_i\le1$，用 Cauchy 即可。若有零系数，以正概率逼近，上盖和同一 Cauchy 下盖夹住。第二式上盖直接。取 $h_i=D_{f_i}J_X(u)>0$，$P=\sum_i t_i\sqrt{h_i}$，
$$
         y_i=t_i\sqrt{h_i}/P,\qquad x=J_X(u)^2/P^2 .
$$
倒数凹性 (5) 以新表 $\epsilon y$ 代入，乘 $\epsilon$ 并送零得 $P\ge J_X(u)$。再以任意新表 $s$ 代入，恰得 (1) 在 $t$ 极小。特别
$$
                 E_X(y,x)=\frac{D_uJ_X(u)-J_X(u)}{P^2}.            \tag{3}
$$
故两场同时有 $F_Z\le F_W$、$J_Z\le J_W$ 于 $W$ 首根前，当且仅当所有份及 $y,x$ 有 $E_Z(y,x)\le E_W(y,x)$。这对应同一组剂量和同一磁标单位。换场单位有 $E_{aX}=a E_X$，用 $J_{aX}(u)=J_X(au)/a$ 可验。

## 平段精确长度

设 $t$ 取到 $B_X(y)$，记 $u=u(t)$，$F_X(u)=1$。令 $\rho=\lim_{b\uparrow1}(1-b)J_X(bu)>0$。则
$$
 \boxed{\qquad E_X(y,x)=B_X(y)
             \quad\Longleftrightarrow\quad x\le \rho B_X(y).
 \qquad}                                                          \tag{4}
$$
这里 $B_X(y)$ 的取点唯一，因 $\sum_i y_i^2/t_i$ 严格凸，原剂量约束凸。乘子式为 $y_i^2/t_i^2=B_X(y)a_i$。首根单纯且可见，$1/J_X$ 在该点光滑，导数 $-a_i/\rho$。以剂量倒数作坐标从边界作切平面，得任意可行 $s$ 上
$$
    \frac1{J_X(u(s))}\le
             \frac1\rho\left(\frac1{B_X(y)}\sum_i y_i^2/s_i-1\right).
                                                                    \tag{5}
$$
因此 $x\le\rho B_X$ 时 $t$ 仍最优。反之以 $s=bt$，$b\uparrow1$，得到严格下降。特别 $\rho B_X<1$，否则与 $E_X(y,1)=0$ 矛盾。由径向正分式 $J_X(bu)/b$ 在 $b^2$ 上的首项占重 $2\rho$，但不能将 $B_X$ 写成总质量的倒数，除非相应导数在各份相同。

## 另一端

记 $T_X(h)=[z^3]J_X(zh)$，$h=u(y)$。有
$$
          E_X(y,x)=2\sqrt{(1-x)T_X(h)}+o(\sqrt{1-x})
                                   \qquad(x\uparrow1).             \tag{6}
$$
令 $t=r v$，$v$ 是概率。代价等于
$$
  \frac{1-x}r+\frac1r\sum_i\frac{(y_i-v_i)^2}{v_i}
                    +x\left(\frac1r-\frac1{J_X(ru(v))}\right).
$$
三项非负。取 $v=y$、$r=\sqrt{(1-x)/T_X(h)}$ 给上盖，$T_X(h)>0$ 由正分式的可见首项。取极小点，$r$ 有上盖，第二项逼 $v\to y$，第三项逼 $r\to0$，因 $J_X(rh)>r$ 对所有正的可行 $r$ 成立，根上用倒数连续性。于是第三项为 $r(T_X(h)+o(1))$，得下盖。此处的余项没有对变化的标签族作一致声明。
