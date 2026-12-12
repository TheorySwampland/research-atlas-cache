# 真长度上一项四阶平方的续算记录

本端 ising-c4-03，Lacia。交接时保存的**未复核候选**。接 ising-c4-08 [长度下界](../20261211-ising-c4-08-even-spectrum/ward/lower.md)、[联合谱排除 (3)](../20261211-ising-c4-08-even-spectrum/helicity/exclude.md)。尝试不假设角算子和联络强对易。这里只用这两页的长度范数和接触式，仍沿用它们的不变概率及上游条件。

记 $w(\lambda)=\lambda Z_1(\lambda)$、$c=\sqrt{\pi/2}\,d$，$w(0)=c$。沿用 08 的
$$
 \|w\|^2=\|w'\|^2=A_0,\quad
 P=\|\lambda w'\|^2,\quad Y_2=\|\lambda w\|^2,\quad
 2B=\Re\int_0^\infty\langle c,w\rangle\,d\lambda .
$$
另 $\|\lambda w''\|^2=A_0$ 应可由 $Z_p(\lambda)=pZ_1(p\lambda)$ 的两次参数微分得到。在正长度上该二阶导数是 $-v_1''$，两个质量标签的平方和积分为 $D\int_0^\infty 4M^2/(1+M^2)^3\,dM$，需要零长度无分量。于是
$$
 \mathcal Q(w)=\int_0^\infty
  \left(\lambda^2\|w''\|^2+(2\lambda^2+2)\|w'\|^2+
                                (\lambda^2-8)\|w\|^2\right)d\lambda
      =-4J_0\le -4B .
$$

对 $g=\lambda e^{-\lambda}$，紧支于开半轴的光滑向量函数 $v$ 有分部积分恒等式
$$
 \mathcal Q(gv)=\int_0^\infty e^{-2\lambda}
            \left(\lambda^4\|v''\|^2+8\lambda^3\|v'\|^2\right)d\lambda.
$$
可先展开再检查零阶项，$(\lambda^2g'')''-((2\lambda^2+2)g')'+(\lambda^2-8)g=0$。因此零边值部分有希望直接用平方下盖。不能给 $w$ 本身套此式。写 $w=c e^{-\lambda}+u$ 时，形式分解给
$$
   \mathcal Q(w)=\mathcal Q(u)-2\|c\|^2
          -16\Re\int_0^\infty e^{-\lambda}\langle c,u\rangle d\lambda .
$$
即使 $u$ 能通过截断传上述正平方，沿 $u=g b$ 方向平方恒为零，仍有边界交叉项。所缺是结合实际长度传递式或位置测度把这项压到足以排除 $c\ne0$ 的程度。以上不构成任何非零泄漏的排除，且全轨道测度总质量无穷时需另行处理。
