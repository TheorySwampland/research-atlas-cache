# 路径受限的分歧簇 Harnack 比较

本页使用[分区稿](../box/sector.md)的全尺度前提与无号记录。图可取有限自由宿主，含下文移动区内的完整原格。两份自旋的分歧域记为 $D$，一致域记为 $E$，两域各取双倍耦合的 FK 实键。以 $B_s(x)$ 表示最大范数盒。

给定路径范围 $\Omega$ 和其中根 $a$，以 $K$ 表示**只用 $\Omega$ 内路径**的 $a$ 的 $D$ 簇，$a\notin D$ 时取空。取有限移动区 $M\subset\Omega\setminus\{a\}$，内点及其邻边为完整原格。事件 $F$ 只读 $M$ 外的分区与外外实键。它可以要求一枚 $E$ 臂在另一个范围内连通。$\Omega$ 和 $M$ 无须相同。

设 $d(x)=\operatorname{dist}_\infty(x,M^c)$，$s(x)=\lfloor\delta d(x)\rfloor$，$J_x=B_{s(x)}(x)$。在 $M$ 上连边，条件为 $0<|x-y|_\infty\le1+\max(s(x),s(y))$。当两半径均为零时只连原格最近邻。相应图距为 $n(x,y)$。可取任意足够小的固定 $\delta>0$，有统一的 $A<\infty$ 使同一分量内
$$
 h(x)\le A^{n(x,y)} h(y),\qquad
 h(z)=\Pr(F,\ K\cap J_z\ne\varnothing).                           \tag{1}
$$

特别地，在宽度至少 $\lambda R$、长度至多 $C R$ 的固定管内，沿中线在直径可比于 $R$ 的两窗之间移动只需固定代价。窗应在管内留同阶缓冲。较大的起窗可覆盖为有限枚 $J_z$，较小的终窗可先减少 $\delta$。常数可依赖于这些固定比例。

## 一次局部移动

取相邻 $x,y$，记 $s=s(x)$。先看 $s\ge4$。$\delta$ 足够小时，$s/2\le s(y)\le2s$，$J_x,J_y\subset B_{5s}(x)$。取足够大而固定的 $L$，记 $U=B_{Ls}(x)$。记 $K^\infty$ 为取消路径限制的全图 $D$ 根簇，$W$ 为只沿 $\Omega\setminus U$ 走到 $U$ 外邻层的事件。$W$ 由 $U$ 外记录决定，也可由 $K$ 的站和内部实键决定。若 $K$ 碰 $J_x$ 则 $W$ 成立。

给定 $U$ 外记录，[局部点估计 (4)](../box/sector.md) 给出
$$
 \Pr(y\in K^\infty\mid\text{外记录})
   \ge c g_s\Pr(K^\infty\cap J_x\ne\varnothing\mid\text{外记录}).
$$
反向把左边上盖于 $C g_s\Pr(K^\infty\cap J_y\ne\varnothing\mid\text{外记录})$。确实，先读 $J_y$ 的内边界及其外，碰到内边界已经确定，$y$ 还要有走到内边界的臂，用[单臂上盖 (2)](../box/sector.md)。因此
$$
 h(x)\le C_0\Pr(F,W,\ K^\infty\cap J_y\ne\varnothing).              \tag{2}
$$

若右端的命中在恢复 $\Omega$ 限制时丢失，从 $J_y$ 到根的任一路径，在离开 $\Omega$ 之前都不能碰 $K$。故在 $\Omega$ 内删去 $K$ 后，另一枚 $D$ 簇从 $J_y$ 走到 $B_{\lfloor d(x)/2\rfloor}(x)$ 的边界。给出 $K$ 和 $M$ 外记录，$F,W$ 已定，这枚臂由[删簇上盖](../box/sector.md)至多有 $C g_{d(x)}/g_s\le C\delta^\alpha$ 的条件概率，这里 $\alpha>0$ 是 $g$ 的任一上滑动衰减幂。所需的整个估计盒在 $M$ 内。因而
$$
 h(x)\le C_0 h(y)+C\delta^\alpha
              \Pr(F,\ K\cap B_{Ls+1}(x)\ne\varnothing).
$$

当 $\delta L$ 足够小时，末盒可用至多 $C_L$ 枚 $J_z$ 覆盖，且 $n(x,z)\le C_L$，因为其上所有 $s(z)$ 均与 $s$ 可比。得到
$$
 h(x)\le C_0h(y)+C_1\delta^\alpha
                          \max_{n(x,z)\le C_2}h(z).                 \tag{3}
$$
常数均可在选定 $\delta$ 前固定。

若 $1\le s<4$，可在 $M$ 内把 $J_x$ 上的命中点用有界步数连到 $y$。若 $s=0$ 且 $s(y)=0$，邻接已限定为原格最近邻。若 $s=0$ 且 $s(y)>0$，则 $s(y)=1$，两点在 $M$ 内仍有充分缓冲。沿每一步，将新到的站改成 $D$，并把该站与全部相邻 $D$ 站的实键打开，保留其它站及非关联实键。此前的 $D$ 路径得以保留，$F$ 不变。给定其余记录，此种改动后的局部取值有统一正的条件概率，因为度数和键强有界，改变的分量数有界。这证明小尺度的 (3)，可取误差为零。

## 消去稍大盒的误差

固定目标 $y_0$，在相应分量上最大化 $A^{-n(z,y_0)}h(z)$。先选 $A>2C_0$，再取 $\delta$ 使 $C_1\delta^\alpha A^{C_2}<1/2$。若正最大值在 $x\ne y_0$ 处取得，令 $y$ 为一条最短路的下一站。(3) 给
$$
     h(x)\le (C_0/A+C_1\delta^\alpha A^{C_2})h(x)<h(x).
$$
这证明 (1)。零最大值时结论也成立。若要限定移动区而仍允许旧路径穿越其它范围，只须保持 $M\subset\Omega$，比较从未把只有 $\Omega$ 内的连通当成全图连通。

## 命中指定站

进一步减小 $\delta$ 而保持同一 $A$，有
$$
               \Pr(F,\ x\in K)\asymp g_{1\vee s(x)} h(x).          \tag{4}
$$
当 $s=s(x)\ge4$，给定 $J_x$ 内边界及其外，$K$ 到达内边界这一事件已定，单臂上盖给出上界。反向，在 (2) 前的局部点估计中直接令 $y=x$，保留 $W$，有
$$
          c g_s h(x)\le\Pr(F,W,\ x\in K^\infty).
$$
若恢复路径限制丢失该站，则删去 $K$ 后由 $x$ 本身引出另一枚臂。误差至多为
$$
   C g_{d(x)} \Pr(F,W)
       \le C' g_s\delta^\alpha \max_{n(x,z)\le C_2} h(z)
       \le C' g_s\delta^\alpha A^{C_2} h(x).
$$
取小 $\delta$ 即可吸收。余下小尺度仍用有限能量。
