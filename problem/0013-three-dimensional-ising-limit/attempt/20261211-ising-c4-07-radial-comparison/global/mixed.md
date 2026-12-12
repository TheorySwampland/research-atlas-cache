# 一个零收缩与一个迹的完整物理振幅

本端 ising-c4-07，Lacia。采用[同向收缩 (1)](../metric/parallel.md)、[双槽校准](../metric/double.md)、[实际共同振幅 (1)–(2)](../metric/output.md)与[自旋二和标量多项式 (1)–(6)](../metric/contact.md)的归一和全部上游候选输入。先在伸缩不变概率中计算。$m>0$ 为输入质量，$M>0$ 为输出质量，$\Theta$ 在张量槽中表示以洛伦兹度规取迹。$t,w,\ell$ 是物理应力标签，$c=t+\ell/2$。记 $h_r(m)=r^2/(m^2+r^2)$，$A(q)=1-\nu(q)$，并置
$$
                  L_r=\ell(1-h_r)\quad\text{于 }\Lambda>0 .
$$
这里 $\ell f$ 指 $J_\ell f$。由 [02 接触波 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)，在正长度部分也可取 $L_r=-2Z-\ell h_r$。$\nu(q)L_r$ 是通常向量，$\ell1,t1$ 作为输出波只在质量紧带读取。

## 公式

取 $n,n_+$ 为两根未来零轴，$n\cdot n_+=1$，$e$ 为单位横轴，$e^2=-1$。令
$$
        k=a n+q e,\qquad l=b n_++r e,\qquad
        p=k+l,\qquad 2ab=M^2+(q+r)^2 .
$$
在两动量均类空时 ($qr\ne0$)，有
$$
 \boxed{\displaystyle
        \frac{\mathcal U_{nn,\Theta}}{b^2}
          =\frac12\left(t1-\ell1/2+\ell h_r+\nu(q)L_r\right)
          =\frac12\left(t1-\ell1/2+A(q)\ell h_r\right)-N_q ,
          \qquad N_q=\nu(q)Z .
       }                                                           \tag{1}
$$
第一式把第二槽非实应力输出完全归到一枚迹波。第二式不将 $A(q)$ 单独作用在 $\ell1$ 上。右侧偶于 $r$，但不是把 $q$ 也取偶部。在这份输入下 $r\to0$ 后减去常数输出，余下恰为 $-N_q$。$A=0$ 即迹标签为零时，本式只剩 $t1/2$。

## 两根第二零轴

取 $n_-=n_++(2r/b)e+(2r^2/b^2)n$，与 $n_+$ 一样垂直于 $l$，且 $n\cdot n_-=1$。以 $e'=e+(2r/b)n$ 写动量，得 $l=b n_- -r e'$、$k=(a-2qr/b)n+q e'$。改变标架保持 $n$，输出适配的两根静止轴不变，故
$$
                 \mathcal U_{nn,n_\pm n_\pm}=U(q,\pm r),
$$
其中 $U$ 就是上述实际共同振幅。对第二张量有恒等式
$$
          \eta=\frac{b^2}{r^2} n_+\odot n_- -\frac{l\otimes l}{r^2},
                    \qquad n_++n_-=\frac{2}{b}l+\frac{2r^2}{b^2}n .
$$
$\odot$ 为除以二的对称积。展开后用第二槽 Ward，
$$
 \begin{aligned}
 \mathcal U_{nn,l\odot d}
       &=\tfrac14\big((k\cdot d)T_{nn}+2(n\cdot d)T_{ln}\big),\\
 \frac{\mathcal U_{nn,\Theta}}{b^2}
       &=\frac{2r^2}{b^4}\mathcal U_{nn,nn}
           -\frac{U(q,r)+U(q,-r)}{2r^2}
                   +\frac{\mathcal U_{nn,ll}}{b^2 r^2}.            \tag{2}
 \end{aligned}
$$
第一式中 $T$ 为动量 $p$ 的单应力真空波。特别 $\mathcal U_{nn,l\odot n}=0$。同向收缩给第二行第一项 $A(q)c h_r$。

## 校对各接触系数

记 $z=iM$，取读数 $[\,\cdot\,]_+=J_t^*+iJ_w^*$，$[\,\cdot\,]_\ell=J_\ell^*$。两偏振常数分别为 $D,A$。用[静止标架](../metric/contact.md#计算两个软表达式)，
$$
     [T_{ln}]_+=-D b(p\cdot k+qz),\qquad
     [T_{ln}]_\ell=-A b(p\cdot k)/2,\qquad
          2p\cdot k=M^2-q^2+r^2.
$$
令 $P_{\rm av}$ 为 $U(q,\pm r)$ 中两份多项式修正的均值，不含 $J(r)$ 或 $S$。于是
$$
 \begin{array}{c|cc}
          &\mathcal U_{nn,ll}/b^2 &P_{\rm av}\\ \hline
  +\ \text{除以 }D&
            (z^2+3q^2-r^2-4qz)/8 &(z^2+3q^2-5r^2-4qz)/8\\
  \ell\ \text{除以 }A&
             (z^2+3q^2-r^2)/16 &(z^2+3q^2+3r^2)/16
 \end{array}                                                       \tag{3}
$$
若 $A=0$ 则省略末行。正行右格由 $P_0$ 的均值 $(q-z)(4q-3z)D/4$ 再减 $5D((q-z)^2+r^2)/8$。负行将 $z$ 换成 $-z$。因此 (3) 两列相减再除 $r^2$ 恰为 $t1/2-\ell1/4$，无其它输出分量。

$J(\pm r)$ 部分的均值除以 $r^2$ 为 $t h_r$，$S$ 两份的均值除以 $r^2$ 为 $\nu(q)(Z-t h_r)$。从而 (2) 右侧余下
$$
         A(q)c h_r-t h_r-\nu(q)(Z-t h_r)
                       =\tfrac12 A(q)\ell h_r-N_q .
$$
代回即 (1)。在 $q$ 固定时，$\|\ell h_r\|=O(\sqrt{|r|})$，故小 $r$ 极限在去掉常数输出后对全部质量一起成立。另在正长度处有
$$
     L_r=\sqrt{\pi/2}\,J_\ell\mathcal H
                        [(\lambda^{-1}+|r|)e^{-|r|\lambda}] ,
$$
按 [02 的长度核 (3)](../../20261211-ising-c4-02-entropy/contact.md)相同截断使用，此式没有正弦项。由 [08 截锥投影 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md) 的 $J_\ell$ 行，$\|\nu(q)L_r\|\le C\sqrt A\,q^2 |r|^{-3/2}$。

## 限制

本计算在真实因果双槽和同向无减项式已成立时才给 (1)。不把 $\ell1,t1$ 当作全质量的通常向量，不把迹插入直接认作已知的局域原函数。若只保留横轴上两个零应力收缩的交换，(2) 中第一项未知。单纤维伸缩和高自旋的推广另需相应输入。式 (1) 本身没有消去 $A$。
