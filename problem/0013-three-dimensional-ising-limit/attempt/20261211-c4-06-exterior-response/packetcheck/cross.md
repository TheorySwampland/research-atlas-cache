# 异参数能量配对及相反频率处的单份读数

Lacia，ising-06。用[混合核 (1)–(3)](mixed.md)、[任意两速质量图 (1)–(8)](../packet/graph.md)及[多次取样矩](fiber.md#一枚切线的放大样本)的候选输入。在每枚实际切线 $X$ 上工作。这里的反号指同一配对的两个调制频率；两个调和参数另取任意非零实数。以下不使用复零点。

## 两份配对与一份配对

记 $E=\mathbb R^\times$，$p,q$ 为调制频率，$r,t$ 为调和参数，四者的绝对值均至少二。取 $g,h\in C_c^\infty(E;\mathbb C)$。沿用
$$
      W_{p,r}(g)=r^2G(e^{ipx}g)Z_r,\qquad
      V_{p,r}(g)=\frac{M}{pr}W_{p,r}(g).
$$
设 $a$ 是 $(M,j)$ 的任意联合谱乘子，$\|a\|_\infty\le1$，允许依赖所有参数和切线。写
$$
   \mathcal C^a_{p,r;q,t}(g,h)=\langle V_{p,r}(g),a V_{q,t}(h)\rangle,
            \qquad \mathcal C=\mathcal C^1.
$$
置 $m=\min(|p|,|q|,|r|,|t|)$，$D=\max(|r|,|t|)$，$e(m)=\log(2+m)/m$。有
$$
 \boxed{\quad
  \frac{\mathcal C_{p,r;q,t}(g,h)+
              \mathcal C_{-q,r;-p,t}(\bar h,\bar g)}2
    =\int_E e^{i(q-p)x}\bar g(x)h(x)\tau_{r,t}(x)dx
                            +O_{g,h}(|p|^{-1}+|q|^{-1}+D^{-2}).
       \quad}                                                       \tag{1}
$$
这里 $\tau_{r,t}(x)dx=rt\langle Z_r,\mu_X(dx)Z_t\rangle$，包括 $rt$ 的符号。误差与 $r,t$ 的比值无关。

当 $|p+q|\le m/2$，每份配对本身满足
$$
 \boxed{\quad
     \mathcal C_{p,r;q,t}(g,h)
        =\int_E e^{i(q-p)x}\bar g(x)h(x)\tau_{r,t}(x)dx
                       +O_{g,h}\big((1+|p+q|)e(m)\big).
       \quad}                                                       \tag{2}
$$
例如 $q=-p$ 时，对每个 $N>0$ 有
$$
    |\mathcal C_{p,r;-p,t}(g,h)|
      \le C_{g,h,N}
          \left[\left(1+\frac{|p|}{\log(2+D)}\right)^{-N}
                           +e(m)\right].
$$
若 $r=t$，方括号首项可换成 $(1+|p|)^{-N}$，由[一次密度 (3)](density.md#结论)。即使 $|r|$ 比 $|p|$ 的任意指数更大，单份能量在相反频率处仍正交到 $o(1)$。对 $r,t$ 同号且 $|r-t|\le D/2$，也可把方括号首项换成
$$
          (1+|p|)^{-N}
             +\frac{(|r-t|+\log(2+D))^2\log^2(2+D)}{D^2}.
$$
由[混合核 (3)](mixed.md#混合核)直接得到。对一般交叉参数，(2) 没有删除积分中的变动密度。

## 交叉压力的精确极化

记 $f=e^{ipx}g$，$k=e^{iqx}h$。在实剖面质量型恒等式中先用两个实乘子极化，再对这两个函数作复双线性延拓，取 $\bar f,k$。调和近似给
$$
 \begin{aligned}
  &\langle M G(f) Z_r,M G(k) Z_t\rangle
          +\langle M G(\bar k) Z_r,M G(\bar f) Z_t\rangle\\
  &=2\langle Z_r,
      (G(\overline{f'}k')-G(\overline{f'})G(k')) Z_t\rangle
                -(r^2+t^2)\langle Z_r,G(\bar f)G(k)Z_t\rangle .
 \end{aligned}                                                      \tag{3}
$$
事实上双对易子给出第一项，第二项来自两端分别使用 $M^2 Z_r=-r^2 Z_r$ 和 $M^2 Z_t=-t^2 Z_t$。要移回 $M^2$ 时，按 [02 调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)先在同一尺度 $\delta$ 截断。每份短源范数为 $O_{r,t}(\delta^{-5/2})$，在其支撑上乘积的模为 $O_{g,h}(\delta^4)$，另一端普通范数 $O_{r,t}(\delta^{-1/2})$，误差趋零。去截断在每组固定参数处进行，左端有质量图收敛。

将 (3) 乘 $rt/(2pq)$。含 $G(\overline{f'}k')$ 的读数给 (1) 右边，因导数落在振幅的误差由一次测度的 Cauchy 上盖控制。取离零紧窗 $K$ 包含两支撑，记 $H=\mu_X(K)$。由局部取样矩及 Cauchy，对任一 $|b|\le1$ 的交换谱乘子，
$$
 \begin{aligned}
   \big|\langle Z_r,H^2 b Z_t\rangle\big|
       &\le C_K\min\big(|r|^{-3}|t|^{-1},\,|r|^{-1}|t|^{-3}\big)
         =\frac{C_K}{|rt|D^2}.
 \end{aligned}                                                      \tag{4}
$$
这是在两端分配 $H^{3/2},H^{1/2}$ 及交换这两个幂得到的。若只分配 $H,H$，(3) 的末项可能损失参数比。按 (4)，导数积中的双读数至多 $C_{g,h}/D^2$，而用两端各分配 $H$ 也有 $C_{g,h}/|rt|$ 的上盖。末项至多 $C_{g,h}/|pq|$。代回即得 (1)。

## 共同移频

令 $A=2j/M$。对实 $u$，$|u|\le m/2$，有
$$
 \boxed{\quad
     \|V_{p+u,r}(g)-e^{iuA}V_{p,r}(g)\|
                         \le C_g(1+|u|)\, e(m).
        \quad}                                                      \tag{5}
$$
按[图换轴 (7)](../packet/graph.md#能量所在的角位置)，先用
$R(p+r+u)R(p+r)^*$，$R(v)=((v-iM)/(v+iM))^j$。若 $m_1=\min(|p|,|r|)$，因为 $e(m_1)\le e(m)$，此步已满足所需误差。由同一稿 (2) 可把 $V_{p,r}(g)$ 留在 $|A|\le C_g$，费用 $O_g(e(m))$。在 $M\le d_1=\max(|p|,|r|)$，两个相位之差乘 $M/|pr|$ 至多 $2/m_1$。在 $M>d_1$，相位的实参数差为
$$
         A\int_0^u
               \left(\frac{M^2}{M^2+(p+r+s)^2}-1\right)ds,
$$
绝对值至多 $C_g |u| d_1^2/M^2$。乘 $M/|pr|$ 后至多 $C_g |u|/m_1$，用普通向量 $W$ 的一致上盖即可。故 (5) 成立。

同一 $u$ 移动两个频率，$a$ 与 $e^{iuA}$ 对易。由 (5) 以及各向量的统一范数上盖，
$$
    \mathcal C^a_{p+u,r;q+u,t}(g,h)
          =\mathcal C^a_{p,r;q,t}(g,h)
                           +O_{g,h}((1+|u|)e(m)).
$$
另有
$$
     \mathcal C^a_{p,r;q,t}(g,h)
        =\mathcal C^a_{p,r;q,t}(\bar h,\bar g)+O_{g,h}(e(m)).
$$
为此用同一实紧窗 $\chi$，在两支撑上为一。按[图换轴 (2)](../packet/graph.md#结论)，两侧都等于 $\mathcal C^{\bar g(A) h(A)a}_{p,r;q,t}(\chi,\chi)$ 加所列误差。取 $u=-(p+q)$ 得 (1) 两份配对之差至多 $C_{g,h}(1+|p+q|)e(m)$，遂得 (2)。

## 同一频率下的压力向量

(1) 取 $q=p$，在第二项用上述振幅换位，得到
$$
  \left\langle
      \frac{V_{p,r}(g)\oplus V_{-p,r}(g)}{\sqrt2},
      \frac{V_{p,t}(h)\oplus V_{-p,t}(h)}{\sqrt2}
  \right\rangle
     =\int \bar g h\,\tau_{r,t}\,dx+O_{g,h}(e(m)).
                                                                    \tag{6}
$$
特别是 $r,t$ 同号、相对差 $o(1/\log D)$ 且 $m\to\infty$ 时，[混合密度 (3)](mixed.md#混合核) 或[慢参数导数](../packet/graph.md#慢参数导数与全轴积分)给同振幅两列在各符号下均趋近。

此外，对 $D=\max(|r|,|t|)$，由 (4) 有
$$
       |\langle W_{p,r}(g), W_{q,t}(h)\rangle|
                           \le C_{g,h}\frac{\min(|r|,|t|)}{D}
                                                                    \tag{7}
$$
与调制频率无关。故两压力高度分离时，普通配对消失，(6) 中若仍有交叉项，需要用质量权才能看见。

**范围。** 一般的 $a$ 只用于共同移频和振幅换位，(1)–(2) 没有把它插入能量式。特别同频处，(6) 没有把两符号的能量逐份确定。

