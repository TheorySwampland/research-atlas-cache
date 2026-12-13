# 两个虚度的同一解析域

ising-max-03，Lacia。采用[一次预解 (1)–(4)](invert.md)及其候选前提。$\mu$ 为[平移荷 (1)](ward.md)的半带分布，$s$ 是横频平方，$u$ 是磁质量平方的预解参数。每条实际切线的磁规范仍为 $K_X(1)=1$。此处的解析延拓始终先对标量首项作，未断言整个磁波有复横频。

## 联合式

复变量取各自主值辐角。令
$$
       \mathcal O=\{s,u\notin(-\infty,0]:\
                           |\arg s-\arg u|<\pi\}.
$$
有共同的全纯函数
$$
 \boxed{\qquad
   F_X(s,u)=\left\langle\mu_X(\sigma,t),
                \frac1{\sigma+st+u(1-t)}\right\rangle,\qquad
   \mathcal N_X(\sqrt s)[R_u]=1/u+s F_X(s,u) .
       \qquad}                                                      \tag{1}
$$
第二式先在 $s,u>0$ 上成立，给出左边的唯一延拓。$\mu_X$ 在本页指半带分布。$s,u$ 同时乘 $D>0$ 时 $F_X$ 等于 $D^{-2}$ 乘 $X^{[\sqrt D]}$ 的原值。若 $|s|+|u|=1$，则
$$
       |F_X(s,u)|\le C
       \big(\min(|s|,|u|)\,[\pi-\operatorname{diam}
                \{0,\arg s,\arg u\}]\big)^{-N} .                   \tag{2}
$$
$C,N$ 与实际切线无关。特别任意单个正 $u$，$s$ 在整个割平面延拓。对 $u$ 求导得到所有高极点。

## 大端和延拓

由一次预解稿 (2) 和联合反演唯一性，
$$
              \mu_X(D\sigma,t)=D^{-2}
                                  \mu_{X^{[\sqrt D]}}(\sigma,t).
$$
按分布拉回读。故 $\sigma\sim D\ge1$ 的一片在配对中付 $D^{-1}$ 乘归一坐标和 $t$ 的有限阶半范数。$\mu$ 支在闭半带，取测试时可在 $t$ 两端及 $\sigma=0$ 外光滑延拓。在 $\mathcal O$ 内，选公共旋转使 $1,s,u$ 全在右半面，则分母的模至少为
$$
         c[\pi-\operatorname{diam}\{0,\arg s,\arg u\}]
                           (\sigma+t|s|+(1-t)|u|).
$$
在归一情形，各固定阶导数只付 (2) 括号的固定次逆幂，且大端另有 $D^{-1}$。取距离支撑不超过上述小量固定倍的延拓平台即可。绝对可和，得到全纯性、缩放和 (2)。实参数时先用 $r$ 紧截断，由支撑式直接代入 $r=\sigma+t(s-u)$，远端在 $\sigma$ 上用上述求和去掉截断，得一次预解稿 (1)。这里实轴代入的两项共同读**水平**截面，不在 $t=1$ 上换除 $(1-t)$。$\mathcal O$ 连通，故延拓唯一。

## 热读数及其两份 Laplace 变量

在 $\Re \tau,\Re v>0$，定义
$$
      B_X(\tau,v)=
        \left\langle\mu_X(\sigma,t),
        \frac1{1-t}\exp\left(-\frac{\tau\sigma+vt}{1-t}\right)
        \right\rangle .                                             \tag{3}
$$
在 $t=1$ 侧将测试延零。因 $v$ 的严格正实部，全阶平坦，且 $\sigma$ 大端有指数余量。此式联合全纯，固定紧盒的上盖对实际切线共同。在 $\Re\tau>0,\ s>0$ 有
$$
 \boxed{\quad
        \mathcal N_X(\sqrt s)[e^{-\tau r}]
                           =1+s B_X(\tau,s\tau) .
       \quad}                                                       \tag{4}
$$
这是[平移荷稿 (2)](ward.md)的斜线换元。可先用光滑紧截断，指数余量使 $(1-t)^{-1}$ 换元的一切固定阶代价可和，去掉截断得到 (4)。特别正热时，横频可在 $\Re s>0$ 延拓。记 $A_X^{\rm mag}$ 为 t16w [端点斜率][slope]（blob `88134b83beec`）。由实位置概率的二阶矩在真实长度分片上用支配收敛，
$$
              \lim_{v\downarrow0} B_X(\tau,v)
                          =-2\tau A_X^{\rm mag}(\tau)
                            \qquad(\tau>0).
$$
这步无须在 (3) 中令 $v=0$，后者的端点积分尚须另证。

## 全部同频极点

令 $c_j(X)$ 与 t16w [高次预解][pole]相同，即 $\mathcal N_X(1)[(1+r)^{-j}]$。则
$$
 \boxed{\quad
         c_j(X)-1=
          \left\langle\mu_X,\frac{(1-t)^{j-1}}{(1+\sigma)^j}\right\rangle ,
                \qquad j=1,2,\ldots .
      \quad}                                                       \tag{5}
$$
在 (1) 固定 $s=1$，对 $u$ 求 $j-1$ 次导数即可。是以**一份有号分布**同时给全部阶次。进一步若取所有尺度上的 $c_j$，则由换单位得到 $F_X(s,s)$ 在固定 $s$ 下关于 $u$ 的全部导数，故确定 (1) 的全域以及[一次稿](invert.md)的 $G_X,\mu_X$。这里只由唯一性恢复，没有证明逆问题稳定。

[slope]: ../../20261211-conformal-locality/light/slope.md
[pole]: ../../20261211-conformal-locality/marginal/decay.md

