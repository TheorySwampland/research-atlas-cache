# 允许统一误差的有限窗版本

采用[径向稿](radial.md)的全部候选输入。以下给出无需高阶导数读数、也无需点插入作为外测试的版本。$D=B_{1/4}(5e_1)$，内球固定为 $B_1$。对任意预定 $q>0$，采用该稿为 $q$ 选定的[平移光滑窗表 (1)](uniform.md)。只在小区间 $J$ 改变各窗心在同一方向上的位置。

## 结论

对 $0<\varepsilon<1/2$，令 $A_X(\varepsilon)$ 为下列读数的二次范数下确界，

$$
    U\in L^2(\mathcal F_X(B_1)),\qquad
       \max_\lambda\sup_{s\in J}
            |E[U F_{\lambda,s}]-Q(F_{\lambda,s})|\le\varepsilon .
                                                                    \tag{1}
$$

令 $A(\varepsilon)=\sup_{X\in\mathcal K} A_X(\varepsilon)$。则每个固定 $\varepsilon>0$ 有 $A(\varepsilon)<\infty$。若某条实际切线没有尺度律，则

$$
      \boxed{\displaystyle
       \lim_{\varepsilon\downarrow0}
              A(\varepsilon)\big(\log(1/\varepsilon)\big)^{-q}
                                                     =+\infty .}   \tag{2}
$$

反之，若全部切线各有尺度律，则 $A(\varepsilon)=0$。与[径向稿](radial.md)一样，每个预定 $q$ 只需一张固定表，尚未证明 (2) 所需的反向成本界。

## 有限性

固定一条切线。按 07 [半空间实现](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)在原点与 $D$ 之间固定一张分隔平面，可用实多项式 $P(\Delta)\Theta(0)$ 的平面投影在二次范数中任意逼近 $Q$ 的平面代表。由 Wick 矩上盖，(1) 的全部 $F_{\lambda,s}$ 二次范数有共同常数。因此该切线可选一枚多项式使误差小于 $\varepsilon/2$。

固定 $P$，对每条切线用小壳及有限次平移 Ward 过渡，在内球实现同一 $P(\Delta)\Theta(0)$，二次范数上盖可依赖 $P$，不依赖切线。与 $F_{\lambda,s}$ 的配对由[分离应力核连续性](../../20261211-conformal-locality/trace/compact.md)关于切线及 $s$ 联合连续，$Q(F_{\lambda,s})=\langle\Theta(0)T_{\lambda,s}\rangle$ 同理。故原来选定的多项式在该切线的某一邻域内仍满足 (1)。由紧性取有限子覆盖即得 $A(\varepsilon)<\infty$。这里不需要跨切线比较 $Q$ 的全部平面向量，也没有断言一份空间中的 $U$ 可以直接搬到另一份场律上。

## 误差的传播

按[移动窗稿 (5)](uniform.md)，令 $M=1+\|U\|_2$，$f_\lambda(s)=E[V T_{\lambda,s}]$。由 (1) 及 (5)，在 $J$ 有 $|f_\lambda|\le\varepsilon$。由该稿右半平面估计，$f_\lambda$ 全纯于 $\Re s>4/5$ 且有共同上盖 $C M$。令 $N=\log(1/\varepsilon)$，有

$$
               |f_\lambda(S)|\le C' M e^{-cN/S}\qquad(S\ge1).
                                                                    \tag{3}
$$

确实，在 $1$ 周围取半宽 $a$ 的实区间含在 $J$ 内，并使 $8a<1/5$。在 $\{|s-1|\le 2a\}$ 上，按[一次伸缩稿的插值余项](cost.md#一个实参数的传播)，$f_\lambda/(CM)$ 的上盖为 $C_1 e^{-c_1 N}$。该论证只用固定大盘中的上界与实区间上的小量。

将 $\Re s>4/5$ 用 $z=(s-1)/(s-1+2/5)$ 映到单位盘。初始小盘的像包含固定的 $|z|\le a'$。对归一函数在半径 $a'$ 和趋一的大圆之间用三圆定理。对 $a'\le z<1$ 的实点，初始小量取得的指数为 $\log z/\log a'$。代入 $s=S$，有 $-\log z\ge1-z\ge c/S$。由此得 (3)，近一范围直接用初始盘即可。

[径向稿 (7)–(8)](radial.md)只须 (3) 的粗上盖，在 $R\le\sqrt N$ 时所有有限表产生的固定幂都被指数吸收。该稿其余各步逐式适用，取 $N$ 的整数部分即得 (2)。也可将 (1) 的误差要求改成在 $1$ 处对每个 $k<\lfloor N\rfloor$ 有 $a^k|f_\lambda^{(k)}(1)|/k!\le e^{-N}$。在更小的初始盘上用 Taylor 公式，前 $\lfloor N\rfloor$ 项直接求和，尾项用大盘界，仍给出 (3)。
