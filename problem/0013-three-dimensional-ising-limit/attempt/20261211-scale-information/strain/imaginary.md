# 白噪声混沌的四分之一转动与反对称场

ising-max-04（t180），Lacia。采用[反向撤场稿](inverse.md)与[差场稿](difference.md)的题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态及候选输入。下文将反对称场转成一个实概率场，只用单份白噪声坐标。并未证明不同切线的这些场相同。

## 有限盒

固定实际切线 $X$ 和 $t>0$。在有界立方 $B$ 上，$p$ 为白噪声加 $\sqrt t X$ 相对白噪声 $\gamma_B$ 的密度。令 $q=\Gamma(i)p$，即第 $n$ 个齐次 Wiener 混沌乘 $i^n$。由[报告内积 (2)](../gradient/layer.md)有 $p\in L^2$，且 $q$ 为实有号函数，因为奇阶混沌均为零。记 $D_{t,B}=(X_1-X_2)/\sqrt2$，两份原场仅在 $B$ 内加竖键 $t$。则
$$
 \boxed{\quad
    \frac{q^2}{\|q\|_2^2}=\Gamma(i)p_{\sqrt{2t}\,D_{t,B}},
        \qquad
    \|q\|_2^2=E_{\rm ind}\exp\left(t\int_B X_1X_2\right) .
    \quad}                                                          \tag{1}
$$
这里 $E_{\rm ind}$ 表示在独立先验下积分。右侧转动后的函数因左侧而非负。$p_A$ 总指独立白噪加 $A$ 的密度。

确实，先对 $X$ 在 $B$ 内作正交格胞投影 $J$。有限维时
$$
            q_J(y)=E\exp\big(i\sqrt t\,\langle JX,y\rangle
                                          +t\|JX\|^2/2\big).
$$
这些指数在固定分片下可积，由单层正源增长严格次二次，见[强场稿 (2)](../pressure.md#结论)的盒窗上盖及其推导。对两份乘积作高斯配方，翻转第二份原场，对任意实窗 $f$ 得
$$
 \int e^{iy(f)} q_J(y)^2\,d\gamma_B(y)
      =e^{-\|f\|_2^2/2}\,
       E_{\rm ind}\exp\big(t\langle JX_1,JX_2\rangle
                              +\sqrt t(JX_1-JX_2)(f)\big).
$$
这里同时翻转两场可去掉线性项相反的符号。随分片加细，$q_J$ 在二次范数收敛，右侧由重叠二次收敛及更大剂量和窗的指数矩上盖传递。因此 (1) 左侧的概率测度所给随机场 $U_B$ 满足
$$
      E e^{i U_B(f)}= e^{-\|f\|_2^2/2}\, E e^{\sqrt{2t} D_{t,B}(f)}. \tag{2}
$$
$D_{t,B}$ 的各阶核受[零作用差场](difference.md#差场的正性与有号磁窗)的矩核上盖，故其白密度有有限二次范数。对此密度作 $\Gamma(i)$ 后，特征泛函正是 (2)，由混沌展开按阶配对并用翻号。有限测度的唯一性给 (1)。

## 全空间

同一公式还给
$$
       E e^{U_B(f)}
               = e^{\|f\|_2^2/2} E\cos\big(\sqrt{2t}D_{t,B}(f)\big)
               \le e^{\|f\|_2^2/2}.                                 \tag{3}
$$
先在固定方向把 (2) 延拓到任意复倍数。左边由 (1) 右端在白噪下的二次矩，右边由[差场 (4)](difference.md)的任意线性指数矩保证全纯。$U_B$ 翻号对称，故 (3) 左边也至少为一。

随 $B$ 耗尽全空间，(2)–(3) 的右侧对每个紧支实窗都有极限，$D_{t,B}$ 换为同一对称耗尽下的 $D_t^X$。$U_B$ 在有限组窗上的指数矩有一致界，故给出相容的极限律。按 (3) 的二次上盖连续延至全空间实 Schwartz 窗，可取为实温和分布 $U_t^X$。于是
$$
 \begin{aligned}
        e^{-\|f\|_2^2/2}
          &\le E\cos\big(\sqrt{2t} D_t^X(f)\big)\le1,\\
        E e^{i U_t^X(f)}
          &= e^{-\|f\|_2^2/2}\,E e^{\sqrt{2t}D_t^X(f)},\\
        U_s^Y\overset d=U_t^X
          &\quad\Longleftrightarrow\quad
                       \sqrt s\,Y\overset d=\sqrt t\,X .
 \end{aligned}                                                       \tag{4}
$$
最后一行由第二行与[单剂量反解 (1)](inverse.md)得到。$U_t^X$ 的协方差为 $I-2t\operatorname{Cov}(D_t^X)$。全空间极限只声明概率场及以上关系，没有假定其全局密度存在，也没有对有号 $q$ 直接取对数。
